---
license: Apache-2.0
name: video-ai-server-deploy
description: Deploy and troubleshoot a self-hosted ComfyUI video-generation stack on a newly rented GPU server, including public reverse-proxy access, model selection, and VRAM-aware H3 or Wan workflows.
---

# Video AI Server Deployment

Use this skill when the user asks to set up, migrate, expose, or troubleshoot a rented Linux GPU server for local ComfyUI video generation. It is designed for a workflow that may include text-to-image first-frame generation and image-to-video.

## Scope and Authorization

- Treat login details, temporary passwords, device IDs, API keys, and public URLs as secrets. Do not put them in files, workflows, logs, commits, or final responses. Prefer SSH; use remote-desktop credentials only when the task truly needs a desktop UI.
- Before installing, changing firewall rules, changing Nginx, downloading large checkpoints, or exposing a port, confirm the target host, GPU, disk space, current services, and the user's requested scope.
- Do not delete models, workflows, or user outputs. Install experimental stacks in a separate directory and use a separate port.
- Do not run two H3 inference services at once on a single consumer GPU. Stop or unload the other service before a real H3 generation test.

## Start With a Hardware Decision

Collect GPU model/VRAM, RAM, free disk, OS, driver version, and existing processes. Use `nvidia-smi`, `free -h`, `df -h`, and a process check before choosing a model.

- For 10GB-class GPUs: prefer Wan 2.1 1.3B for ComfyUI image-to-video. MiniMax H3 should use the separate DiffSynth NF4 console for short tests; do not promise a ComfyUI H3 workflow will fit.
- For 24GB-class GPUs such as RTX 3090 with 64GB RAM: use MiniMax H3's `pruned_int8_convrot` diffusion model with `qwen3vl_32b_minimax_h3_nvfp4_awq`, CPU/low-VRAM offload, and a 4- or 8-step workflow. Start at 608x352 or 864x480 and short duration, then measure real peak VRAM before scaling up.
- For 48GB+ GPUs: H3 ComfyUI workflows are materially more practical. Native BF16/2K is still a separate capacity tier; do not equate 24GB with full official-quality 2K inference.

Read [H3 compatibility notes](references/h3-compatibility.md) whenever MiniMax H3 is selected.

## Deployment Shape

1. Create an isolated application directory and virtual environment per experiment. Keep model weights in a shared model directory or configure explicit extra model paths; do not silently duplicate large weights.
2. Install a pinned, compatible PyTorch/CUDA pair. Do not upgrade CUDA/PyTorch merely because a community README says to do so; first verify the existing driver and extension compatibility.
3. Start ComfyUI bound to `127.0.0.1` on a dedicated internal port. Use `--lowvram` for consumer cards and choose `--cpu-vae` only when VAE GPU loading causes an actual memory failure.
4. Put public access behind an authenticated Nginx reverse proxy. Preserve existing routes. Configure WebSocket upgrade headers and long proxy timeouts for ComfyUI.
5. Verify both locally (`curl http://127.0.0.1:<port>/`) and through the public authenticated URL before handing it to the user.
6. Export each successful workflow to `user/default/workflows/` and keep an identifiable local copy. State the exact model filenames the workflow expects.

For an empty Ubuntu/Debian GPU server, read [Tools and deployment runbook](references/tools-and-deployment-runbook.md) before making server changes. It provides the package baseline, service launch pattern, Nginx route shape, and verification sequence. Adapt package names and paths to the detected distribution rather than assuming Ubuntu.

## Model Downloads

- Prefer official source repositories or established ModelScope/Hugging Face publishers. Confirm expected filename, destination, and size before downloading.
- Check free disk first; H3's core model set is tens of gigabytes. Use resumable downloads and verify the final byte size or checksum.
- Do not begin an additional 10GB+ download when the current hardware cannot run the workflow that requires it.
- Keep model variants clear: H3's `NVFP4/AWQ` text encoder, GGUF text encoders, and LoRA variants are not interchangeable solely because their names are similar.

## Test Method

Validate in this order:

1. ComfyUI HTTP health and custom-node loading.
2. Workflow API validation: submit a prompt and check `node_errors` before loading models.
3. A minimal video: one supplied first frame, 608x352, 39 frames (about 1.6 seconds), and 4-8 steps.
4. During a run, inspect `nvidia-smi`, the ComfyUI history endpoint, and the service log. Report the node and exact failure class rather than guessing.
5. Only after one video is written successfully, increase duration, resolution, or add a text-to-image first-frame stage.

Interpret errors carefully:

- `CUDNN_STATUS_NOT_INITIALIZED` during H3 VAE encode on a small GPU often means VAE memory pressure or fragmentation; retry once after stopping competing GPU processes, then consider `--cpu-vae`.
- A real `OutOfMemoryError` during H3 sampling after CPU VAE confirms the model/sampler path exceeds available VRAM; reducing only the VAE will not fix it.
- A white page is usually reverse-proxy base-path, WebSocket, static asset, or route configuration; first test the backend directly and check browser/network logs.

## Workflow Design

- For a practical creator flow, build `text-to-image -> VAE decode -> H3/Wan first_frame -> video` as separate stages. Use a dedicated image checkpoint instead of assuming the video model generates controllable stills.
- Keep prompts and first-frame images replaceable at the workflow edge. Avoid embedding machine-specific paths or credentials.
- Begin with one shot and one action. Verify duration through the model's valid frame-grid rule rather than assuming a raw seconds field is accepted.

## Completion Report

State the public URL, whether authentication is enabled, the active service/port, installed model filenames, the validated workflow path, and the last tested output settings. Clearly distinguish completed verification from untested community claims.
