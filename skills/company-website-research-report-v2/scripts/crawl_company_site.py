#!/usr/bin/env python3
"""Crawl a company website on a single host and emit research-ready JSON."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
from collections import defaultdict, deque
from html.parser import HTMLParser
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urljoin, urlparse, urlunparse
from urllib.request import HTTPRedirectHandler, Request, build_opener


STATIC_EXTENSIONS = re.compile(
    r"\.(?:jpg|jpeg|png|gif|svg|webp|ico|css|js|mjs|map|mp4|mov|avi|wmv|flv|"
    r"pdf|zip|rar|7z|gz|tar|doc|docx|xls|xlsx|ppt|pptx|woff2?|ttf|otf|eot)"
    r"(?:\?.*)?$",
    re.IGNORECASE,
)

SKIP_SCHEMES = ("javascript:", "mailto:", "tel:", "sms:", "wechat:", "weixin:")


class CompanyHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.meta_description = ""
        self.og_title = ""
        self.headings: list[str] = []
        self.links: list[dict[str, str]] = []
        self.text_parts: list[str] = []
        self._tag_stack: list[str] = []
        self._current_link: dict[str, str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {k.lower(): v or "" for k, v in attrs}
        self._tag_stack.append(tag)
        if tag == "meta":
            name = attr.get("name", "").lower()
            prop = attr.get("property", "").lower()
            content = attr.get("content", "")
            if name == "description" and content:
                self.meta_description = clean_text(content)
            if prop == "og:title" and content:
                self.og_title = clean_text(content)
        elif tag == "a" and attr.get("href"):
            self._current_link = {"href": attr.get("href", ""), "text": ""}

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._current_link:
            self.links.append(self._current_link)
            self._current_link = None
        for i in range(len(self._tag_stack) - 1, -1, -1):
            if self._tag_stack[i] == tag:
                del self._tag_stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if not data or self._is_ignored_context():
            return
        text = clean_text(data)
        if not text:
            return
        if self._tag_stack and self._tag_stack[-1] == "title":
            self.title_parts.append(text)
        if self._tag_stack and self._tag_stack[-1] in {"h1", "h2", "h3"}:
            self.headings.append(text)
        if self._current_link is not None:
            self._current_link["text"] = clean_text(
                f"{self._current_link.get('text', '')} {text}"
            )
        self.text_parts.append(text)

    def _is_ignored_context(self) -> bool:
        return any(tag in {"script", "style", "svg", "noscript", "iframe"} for tag in self._tag_stack)


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(value or "")).strip()


def normalize_start_url(raw_url: str) -> str:
    parsed = urlparse(raw_url if "://" in raw_url else f"https://{raw_url}")
    if not parsed.netloc:
        raise ValueError(f"Invalid URL: {raw_url}")
    if parsed.scheme.lower() not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS websites are supported")
    path = parsed.path or "/"
    return urlunparse((parsed.scheme or "https", parsed.netloc.lower(), path, "", parsed.query, ""))


def normalize_url(raw_url: str, current_url: str, allowed_host: str) -> str | None:
    if not raw_url:
        return None
    raw_url = html.unescape(raw_url).strip()
    if not raw_url or raw_url.startswith("#") or raw_url.lower().startswith(SKIP_SCHEMES):
        return None
    absolute, _fragment = urldefrag(urljoin(current_url, raw_url))
    parsed = urlparse(absolute)
    if parsed.scheme.lower() not in {"http", "https"}:
        return None
    if parsed.netloc.lower() != allowed_host:
        return None
    path = parsed.path or "/"
    if STATIC_EXTENSIONS.search(path):
        return None
    return urlunparse((parsed.scheme or "https", parsed.netloc.lower(), path, "", parsed.query, ""))


class SameHostRedirectHandler(HTTPRedirectHandler):
    """Keep redirected requests inside the selected website boundary."""

    def __init__(self, allowed_host: str) -> None:
        super().__init__()
        self.allowed_host = allowed_host

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlparse(newurl)
        if target.scheme.lower() not in {"http", "https"} or target.netloc.lower() != self.allowed_host:
            raise HTTPError(req.full_url, code, "Redirect outside selected host blocked", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_text(url: str, timeout: float, user_agent: str, max_bytes: int) -> tuple[str | None, dict[str, str | int]]:
    req = Request(url, headers={"User-Agent": user_agent, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
    try:
        opener = build_opener(SameHostRedirectHandler(urlparse(url).netloc.lower()))
        with opener.open(req, timeout=timeout) as response:
            status = getattr(response, "status", 200)
            content_type = response.headers.get("content-type", "")
            raw = response.read(max_bytes)
    except HTTPError as exc:
        return None, {"url": url, "status": exc.code, "error": str(exc)}
    except URLError as exc:
        return None, {"url": url, "status": 0, "error": str(exc.reason)}
    except Exception as exc:  # pragma: no cover - defensive for network edge cases
        return None, {"url": url, "status": 0, "error": repr(exc)}

    charset = "utf-8"
    match = re.search(r"charset=([\w.-]+)", content_type, re.IGNORECASE)
    if match:
        charset = match.group(1)
    text = raw.decode(charset, errors="ignore")
    return text, {"url": url, "status": status, "content_type": content_type}


def extract_page(url: str, html_text: str, allowed_host: str) -> dict[str, object]:
    parser = CompanyHTMLParser()
    parser.feed(html_text)
    title = clean_text(" ".join(parser.title_parts)) or parser.og_title
    if not title and parser.headings:
        title = parser.headings[0]
    links = []
    seen_links = set()
    for link in parser.links:
        normalized = normalize_url(link.get("href", ""), url, allowed_host)
        if normalized and normalized not in seen_links:
            links.append({"url": normalized, "label": clean_text(link.get("text", ""))})
            seen_links.add(normalized)
    return {
        "url": url,
        "title": title or url,
        "meta_description": parser.meta_description,
        "headings": dedupe(parser.headings)[:20],
        "text": clean_text(" ".join(parser.text_parts))[:20000],
        "links": links,
        "kind": classify_url(url),
    }


def dedupe(values: Iterable[str]) -> list[str]:
    result = []
    seen = set()
    for value in values:
        cleaned = clean_text(value)
        if cleaned and cleaned not in seen:
            result.append(cleaned)
            seen.add(cleaned)
    return result


def classify_url(url: str) -> str:
    path = urlparse(url).path.lower()
    query = urlparse(url).query.lower()
    full = f"{path}?{query}" if query else path
    if re.search(r"(news|article|blog|post|media|press).*(detail|[-_/]\d+|id=)", full):
        return "news-detail"
    if re.search(r"(case|customer|story|project).*(detail|[-_/]\d+|id=)", full):
        return "case-detail"
    if re.search(r"(product|goods|item|sku).*(detail|[-_/]\d+|id=)", full):
        return "product-detail"
    if re.search(r"(job|career|join|recruit).*(detail|[-_/]\d+|id=)", full):
        return "job-detail"
    if any(token in path for token in ("/news", "/blog", "/article", "/media", "/press")):
        return "news-list"
    if any(token in path for token in ("/case", "/customer", "/story", "/project")):
        return "case-list"
    if any(token in path for token in ("/product", "/goods", "/item")):
        return "product-list"
    if any(token in path for token in ("/solution", "/industry", "/deal")):
        return "solution"
    if any(token in path for token in ("/about", "/company", "/profile")):
        return "about"
    if any(token in path for token in ("/contact", "/office")):
        return "contact"
    if any(token in path for token in ("/job", "/career", "/join", "/recruit")):
        return "recruiting"
    if any(token in path for token in ("/privacy", "/legal", "/terms", "/disclaimer")):
        return "legal"
    if re.search(r"/(?:en|english)(?:/|$)", path):
        return "language"
    return "main"


def default_limits() -> dict[str, int]:
    return {
        "news-detail": 35,
        "case-detail": 45,
        "product-detail": 70,
        "job-detail": 30,
        "language": 5,
    }


def probe_discovery(start_url: str, allowed_host: str, timeout: float, user_agent: str) -> tuple[list[str], list[dict[str, object]]]:
    parsed = urlparse(start_url)
    base = urlunparse((parsed.scheme, parsed.netloc, "/", "", "", ""))
    probe_paths = ["robots.txt", "sitemap.xml", "sitemap_index.xml"]
    candidates = []
    probes = []
    for path in probe_paths:
        url = urljoin(base, path)
        text, meta = fetch_text(url, timeout, user_agent, 1_000_000)
        record: dict[str, object] = dict(meta)
        if text:
            record["bytes"] = len(text.encode("utf-8", errors="ignore"))
            if path == "robots.txt":
                for match in re.finditer(r"(?im)^\s*Sitemap:\s*(\S+)", text):
                    normalized = normalize_url(match.group(1), start_url, allowed_host)
                    if normalized:
                        candidates.append(normalized)
            else:
                for match in re.finditer(r"<loc>\s*([^<]+)\s*</loc>", text, re.IGNORECASE):
                    normalized = normalize_url(match.group(1), start_url, allowed_host)
                    if normalized:
                        candidates.append(normalized)
        probes.append(record)
    return dedupe(candidates), probes


def parse_limit_overrides(raw_values: list[str]) -> dict[str, int]:
    overrides = {}
    for raw in raw_values:
        if "=" not in raw:
            raise ValueError(f"Invalid --kind-limit value: {raw}. Use kind=number.")
        key, value = raw.split("=", 1)
        overrides[key.strip()] = int(value)
    return overrides


def crawl(args: argparse.Namespace) -> dict[str, object]:
    start_url = normalize_start_url(args.url)
    allowed_host = urlparse(start_url).netloc.lower()
    limits = default_limits()
    limits.update(parse_limit_overrides(args.kind_limit or []))

    sitemap_candidates, probes = probe_discovery(start_url, allowed_host, args.timeout, args.user_agent)
    queue: deque[str] = deque([start_url])
    for candidate in sitemap_candidates:
        if candidate != start_url:
            queue.append(candidate)

    pages = []
    errors = []
    seen = set()
    kind_counts: defaultdict[str, int] = defaultdict(int)

    while queue and len(pages) < args.max_pages:
        url = queue.popleft()
        if url in seen:
            continue
        seen.add(url)
        kind = classify_url(url)
        if kind_counts[kind] >= limits.get(kind, args.max_pages):
            continue

        text, meta = fetch_text(url, args.timeout, args.user_agent, args.max_bytes)
        content_type = str(meta.get("content_type", "")).lower()
        if not text or ("text/html" not in content_type and "application/xhtml" not in content_type and "xml" not in content_type):
            errors.append(meta)
            continue

        page = extract_page(url, text, allowed_host)
        pages.append(page)
        kind_counts[str(page["kind"])] += 1

        if args.delay:
            time.sleep(args.delay)
        for link in page["links"]:
            linked_url = str(link["url"])
            if linked_url not in seen:
                queue.append(linked_url)

    return {
        "start_url": start_url,
        "allowed_host": allowed_host,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "limits": limits,
        "counts": dict(kind_counts),
        "discovery_probes": probes,
        "sitemap_candidates": sitemap_candidates,
        "pages": pages,
        "errors": errors,
        "queue_remaining": len(queue),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Crawl one company website host for research.")
    parser.add_argument("url", help="Company website URL")
    parser.add_argument("--output", "-o", help="Write JSON to this path. Defaults to stdout.")
    parser.add_argument("--max-pages", type=int, default=220)
    parser.add_argument("--max-bytes", type=int, default=1_500_000)
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--delay", type=float, default=0.05)
    parser.add_argument("--kind-limit", action="append", help="Override kind limit, e.g. news-detail=20")
    parser.add_argument(
        "--user-agent",
        default="Mozilla/5.0 (compatible; CompanyWebsiteResearchSkill/1.0)",
    )
    args = parser.parse_args()

    result = crawl(args)
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(payload)
            handle.write("\n")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
