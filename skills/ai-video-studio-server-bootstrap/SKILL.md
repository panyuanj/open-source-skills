---
license: Apache-2.0
name: ai-video-studio-server-bootstrap
description: Restore or migrate a self-hosted ComfyUI image/video studio from a user-provided backup to a Linux GPU server. Inventory assets, rebuild dependencies and validate workflows. Use for backup restoration, server replacement and recovery planning.
compatibility: Requires SSH access to a Linux GPU server and access to the user's local server backup. Uses shell, SSH/SCP or rsync, and read-only hardware/service checks before mutations.
---

# AI Video Studio Server Bootstrap

Restore a self-hosted AI video studio from its own manifest and workflows. Keep the deployment aligned with the selected backup. For a new installation without a backup, use a deployment workflow instead.

Read [references/example-stack.md](references/example-stack.md) for an illustrative inventory and layout. It is not a record of the target server. Obtain actual paths, versions, services and hardware from the user-provided backup manifest. Do not put passwords, access tokens, cookies, or private URLs into logs, workflow JSON, source files, commits, or this skill.

## Critical backup versus redownloadable assets

Identify the critical-assets backup supplied by the user. It may contain modified workflows, custom nodes, application source, project data, logical database dumps, input assets, generated output and service configuration. Inspect its manifest to determine whether model weights are included. Python environments, Docker layers and caches should normally be rebuilt.

When the user says to restore this backup, follow this order:

1. Read the restore instructions, manifests and transfer logs supplied with the backup; verify its completeness before using it.
2. Provision the new host and recreate ComfyUI / Docker / Python environments from public source.
3. If weights are absent, locate the exact releases required by the restored workflows. [references/public-download-catalog.md](references/public-download-catalog.md) is an example catalog; verify publisher, filename, license and current availability before downloading.
4. Map backup paths to the destination layout. Inspect collisions and preserve current files before restoring; do not assume the backup omits weights.
5. If a logical database dump is included, restore it into the matching application database only after the destination service is healthy and the restore target is confirmed.
6. Restore systemd and Nginx configuration as templates: inspect paths and recreate credentials on the new host rather than copying old authentication secrets.
7. Run the verification sequence in this skill.

Use the critical backup as the source of truth for the user's work. Use public sources only for code dependencies and model weights. This separation avoids spending days downloading reproducible 150+ GB weights over a slow SSH path.

## When restoring an expiring server

1. Identify the backup root from the user's input or available files. Do not infer a machine-specific default path.
2. Read the backup log and manifests first. Do not assume a copy completed merely because its directory exists.
3. Compare free disk space with the manifest, planned outputs and temporary staging. Size the reserve for the selected workflow.
4. Check the new host before upload: OS version, GPU/VRAM, RAM, disk mounts, NVIDIA driver, Docker availability, ports in use, and active services.
5. Restore model assets before application code. Use resumable transfer tooling when available. Never silently duplicate model weights into multiple ComfyUI directories.
6. Recreate virtual environments and Docker images from requirements/compose files rather than copying Python environments, Docker overlay storage, caches, or logs from the old server.
7. Recreate systemd services and Nginx routes only after each underlying service is locally healthy.
8. Test the complete chain in the order below. Report what was actually tested versus what merely exists on disk.

## Target layout

The following layout is an example. Keep paths stable when practical, or update workflows, service units and model-path settings explicitly:

```text
/data/ComfyUI/
  models/
  user/default/workflows/
  custom_nodes/
  input/
  output/
/data/llm/
  glm-4-9b-chat.Q4_K.gguf
/data-extra/
  qwen-image-edit/
  boogu-image/
  flux2-klein/                # optional legacy stack
  ai-video-studio/
```

Mount `/data` and `/data-extra` as dedicated disks where possible. Do not place 150+ GB of model assets on the OS partition. Do not move files across disks or delete the source unless the user explicitly asks.

## Hardware gate

Run these read-only checks first:

```bash
cat /etc/os-release
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
free -h
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
df -hT
ss -ltnp
```

An RTX 3090-class GPU with 24 GB VRAM and 64 GB RAM is an illustrative starting point for quantized H3 with offload, not a compatibility guarantee. Validate the exact model and node revisions. Run one large inference process at a time. Test short outputs before scaling up. Add attention extensions only after checking CUDA/PyTorch compatibility.

If hardware is below the selected model's requirements, explain the limitation and choose a smaller validated variant or omit the optional component. Resolve disk capacity gaps before copying optional weights.

## Restore tiers

Choose the smallest tier that meets the user's request, but explain the trade-off.

| Tier | Restore | Approx. source size | Use |
|---|---|---:|---|
| Core short-drama | H3 models, Boogu, Qwen Edit INT8, GLM, workflows, custom nodes, project data | ~125 GB | Current working image/video chain |
| Full model library | Core plus Qwen Edit FP8 duplicate and Flux Klein legacy set | ~160 GB | Preserve all variants and old workflows |
| Full user state | Full model library plus Comfy input/output and user uploads | ~161 GB+ | Preserve current test outputs and assets |

Treat the Qwen Image Edit FP8 model and Flux Klein as optional only after verifying the user does not rely on old workflows that name them. Do not delete or omit them without calling this out.

A critical-assets-only backup is a smaller recovery tier. If it omits weights, acquire the required releases separately. Check all example inventories and size estimates against the actual manifest.

## Restore order

### 1. System foundation

Use the detected distro's supported package manager. Install SSH, Git, Python, Python venv, FFmpeg, Nginx, Docker Engine/Compose, build tooling, and the NVIDIA container runtime only if the selected services need it. Preserve a compatible existing NVIDIA driver and CUDA/PyTorch pairing; do not upgrade them simply because a community workflow says so.

Create the target directories and set ownership to the chosen non-root operator account. Use systemd services to run persistent components; never rely on an interactive shell surviving logout.

### 2. Restore assets

Copy the backup tree to the target layout. Prefer rsync over SSH with `--partial --append-verify` when it is available, because model files are large and transfer may be interrupted. With a Windows source, use `scp -r` in independently restartable groups and verify file sizes from the manifest after each group.

Copy these groups separately:

1. `/data/ComfyUI/models`
2. `/data-extra/qwen-image-edit`, `/data-extra/boogu-image`, and optional `/data-extra/flux2-klein`
3. `/data/llm/glm-4-9b-chat.Q4_K.gguf`
4. `/data/ComfyUI/user/default/workflows`, `/data/ComfyUI/custom_nodes`, `/data/ComfyUI/input`, `/data/ComfyUI/output`
5. `/data-extra/ai-video-studio` and its user data

Do not restore `venv`, `node_modules`, Docker image layers, build cache, `/var/log`, or model-download caches as a substitute for rebuilding. They are hardware- and OS-dependent and can inflate a backup without improving recoverability.

### 3. ComfyUI and H3

Restore the known ComfyUI source revision or clone a compatible revision, then install dependencies into a fresh environment. Restore the custom node directories and install each node's declared requirements into the same environment. Review import errors before opening workflows.

Launch ComfyUI on loopback, normally `127.0.0.1:8190`, using `--lowvram`. Put authenticated public access behind Nginx and preserve WebSocket upgrade headers and long timeouts. Do not expose the ComfyUI process directly to the internet unless the user expressly requests that trade-off.

Load the validated H3 workflows from `user/default/workflows`. Confirm:

- FL2VA is used for first-frame I2VA.
- Ref2VA is used only for first/last or multi-reference H3 workflows.
- The H3 text encoder and both video/audio VAEs resolve.
- First-frame inputs are not bypassed.
- H3 video and image-generation nodes remain in separate workflows.
- Attention extensions, if present, are compatible with the validated environment.

### 4. Image stacks

Register the restored external model paths in ComfyUI's extra-model-path configuration; do not copy Boogu or Qwen Edit weights into `/data/ComfyUI/models`.

Use Qwen Image Edit INT8 for the established role turnaround and role-plus-background workflows. Use Boogu Image for scene/background and storyboard-image workflows. Validate each with one small image before production resolution. Restore the Qwen FP8 model only when its corresponding workflow is needed.

### 5. GLM and short-drama workbench

Run the local GLM GGUF model through `llama_cpp.server`, defaulting to CPU mode (`--n_gpu_layers 0`) when ComfyUI/H3 needs the GPU. Give it a loopback or Docker-bridge endpoint; do not publicly expose it without authentication.

Restore `ai-video-studio`, rebuild its Docker services from its source configuration, then configure its ComfyUI and GLM endpoints. Preserve its database/volume-backed project data if it was included in the backup. If its web UI returns stale assets, verify the backend, browser cache, Nginx base path, and media URL configuration before blaming the model.

InvokeAI and WorkflowUI are optional interfaces; restore only when the user asks for them. They are not a prerequisite for the ComfyUI-based short-drama workflow.

## Verification sequence

Run one stage at a time. Do not queue the whole chain until each prerequisite works.

1. `curl` the local ComfyUI health page and inspect custom-node import logs.
2. Open and API-validate one image workflow; generate one Boogu scene image.
3. Validate the Qwen Edit role reference workflow with a single reference image.
4. Generate a H3 first-frame video at a conservative resolution and short duration; inspect `nvidia-smi`, ComfyUI history, and the written MP4.
5. Test the H3 first/last or multi-reference path separately.
6. Test GLM script splitting through its local API.
7. Test one short-drama workbench project from script through an image asset and one video segment.
8. Verify the public authenticated URLs only after local services work.

Use [scripts/verify_restore.sh](scripts/verify_restore.sh) after copying assets. It is read-only and reports missing example-profile files, directories, free space, GPU information and service states. Run `bash scripts/verify_restore.sh --help` for configurable roots, ports and service names; adjust the expected model list to match the chosen backup. A successful file check does not prove inference works.

## Completion report

State: destination disk capacity/free space; restored tier; exact model files found; optional items skipped; services and internal ports; authenticated public URLs if configured; workflow paths; one test output per validated stage; and remaining blockers. Clearly mark untested flows as untested.
