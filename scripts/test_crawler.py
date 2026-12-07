#!/usr/bin/env python3
"""Exercise domain boundaries, crawl output and page limits on local fixtures."""
from __future__ import annotations

import argparse
import importlib.util
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills/company-website-research-report-v2/scripts/crawl_company_site.py"
SPEC = importlib.util.spec_from_file_location("crawler", SOURCE)
crawler = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(crawler)


class FixtureHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path == "/redirect-away":
            self.send_response(302)
            self.send_header("Location", self.server.external_url)
            self.end_headers()
            return
        pages = {
            "/": '<title>示例企业</title><a href="/about">About</a><a href="/about#one">Duplicate</a><a href="/manual.pdf">PDF</a><a href="https://example.org/external">External</a><a href="/redirect-away">Redirect</a>',
            "/about": "<title>About</title><h1>产品与服务</h1><p>Verified fixture content.</p>",
            "/robots.txt": "# Local fixture; sitemap is probed separately.",
            "/sitemap.xml": "<urlset><url><loc>/about</loc></url></urlset>",
        }
        if self.path not in pages:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8" if self.path == "/robots.txt" else "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(pages[self.path].encode("utf-8"))


class ExternalHandler(BaseHTTPRequestHandler):
    hits = 0

    def log_message(self, *args):
        pass

    def do_GET(self):
        type(self).hits += 1
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"must not be requested")


class CrawlChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.external = ThreadingHTTPServer(("127.0.0.1", 0), ExternalHandler)
        cls.site = ThreadingHTTPServer(("127.0.0.1", 0), FixtureHandler)
        cls.site.external_url = f"http://127.0.0.1:{cls.external.server_port}/"
        cls.base = f"http://127.0.0.1:{cls.site.server_port}/"
        for server in (cls.external, cls.site):
            threading.Thread(target=server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        for server in (cls.site, cls.external):
            server.shutdown()
            server.server_close()

    def options(self, max_pages=10):
        return argparse.Namespace(url=self.base, kind_limit=[], timeout=2, user_agent="fixture-test", max_pages=max_pages, max_bytes=10000, delay=0)

    def test_output_and_boundaries(self):
        result = crawler.crawl(self.options())
        urls = [page["url"] for page in result["pages"]]
        self.assertEqual(set(urls), {self.base, self.base + "about"})
        self.assertEqual(len(urls), 2)
        self.assertIn("示例企业", result["pages"][0]["title"])
        self.assertEqual(ExternalHandler.hits, 0)
        self.assertTrue(any("Redirect outside" in str(e) for e in result["errors"]))

    def test_page_limit(self):
        self.assertEqual(len(crawler.crawl(self.options(max_pages=1))["pages"]), 1)

    def test_non_web_scheme(self):
        self.assertIsNone(crawler.normalize_url("ftp://127.0.0.1/file", self.base, f"127.0.0.1:{self.site.server_port}"))


if __name__ == "__main__":
    unittest.main()
