# Tools and Deployment Runbook

Use this reference when preparing a newly rented Linux GPU server. It is a baseline for Ubuntu/Debian; inspect the OS first and translate packages for other distributions.

## 1. Preflight and Required Tools

Collect the following before choosing a model or downloading weights:

```bash
nvidia-smi
free -h
df -h /
uname -a
lsb_release -a 2>/dev/null || cat /etc/os-release
ps -ef | grep -E 'python.*(ComfyUI|main\.py)|nginx' | grep -v grep
```

Install only missing baseline tools. On Ubuntu/Debian, the usual set is:

```bash
apt-get update
apt-get install -y git curl wget aria2 ffmpeg nginx apache2-utils \
  python3 python3-venv python3-pip build-essential
```

Purpose of the tools:

| Tool | Use |
|---|---|
| `git`, `curl`, `wget`, `aria2` | source checkout and resumable model downloads |
| `python3`, `venv`, `pip` | isolated ComfyUI runtime |
| `ffmpeg` | MP4/WebM encoding and extracting a prior clip's last frame |
| `nginx`, `apache2-utils` | public reverse proxy and HTTP basic authentication |
| `nvidia-smi` | GPU memory and process inspection |

Do not install or upgrade NVIDIA drivers or PyTorch until the installed driver, CUDA compatibility, and target custom-node requirements have been checked. A working driver should not be changed simply to follow a community README.

## 2. Directory Layout

Use explicit locations so models and experiments do not collide:

```text
/opt/ComfyUI/                  main, validated ComfyUI instance
/opt/comfy-venv/               Python virtual environment for that instance
/opt/ComfyUI/models/           shared model weights
/opt/ComfyUI/input/            user-uploaded first frames
/opt/ComfyUI/output/           generated images and videos
/opt/ComfyUI-<experiment>/     separate experimental instance
/opt/comfy-<experiment>-venv/  optional separate experimental runtime
```

An experimental instance may symlink or declare extra model paths to the shared model directory. Never copy 20GB-plus model files merely to test a workflow.

## 3. Create the Runtime

For a clean ComfyUI deployment, choose a stable ComfyUI revision and a PyTorch build compatible with the installed NVIDIA driver. Keep a record of the selected versions in the service log or deployment note.

Typical shape:

```bash
git clone https://github.com/Comfy-Org/ComfyUI.git /opt/ComfyUI
python3 -m venv /opt/comfy-venv
/opt/comfy-venv/bin/pip install --upgrade pip
/opt/comfy-venv/bin/pip install -r /opt/ComfyUI/requirements.txt
```

Install the selected CUDA-enabled PyTorch build before or alongside ComfyUI requirements when the default package resolution does not provide one. Confirm it sees the GPU:

```bash
/opt/comfy-venv/bin/python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else '')"
```

Only then install the minimum custom nodes required by the selected workflow. Read each node's requirements file first; do not install an entire optional dependency bundle that pulls in unrelated UI, audio, or training packages when the needed runtime dependency is only a small subset.

## 4. Model Download Discipline

Before a large download, check the filename, expected size, publisher, destination, license, and available disk. Prefer resumable transfer:

```bash
aria2c -c -x 8 -s 8 -d /opt/ComfyUI/models/<category> -o <filename> '<trusted-download-url>'
```

After download, check file size and, when available, checksum:

```bash
stat -c '%n %s bytes' /opt/ComfyUI/models/<category>/<filename>
sha256sum /opt/ComfyUI/models/<category>/<filename>
```

Keep model categories correct: `diffusion_models`, `text_encoders`, `vae`, `loras`, `checkpoints`, and `controlnet` are not interchangeable. Do not assume a non-Comfy Diffusers weight can be loaded as a ComfyUI single-file model.

## 5. Launch and Supervision

Bind ComfyUI to loopback, then expose it through Nginx rather than binding it directly to the public network:

```bash
cd /opt/ComfyUI
nohup /opt/comfy-venv/bin/python main.py \
  --listen 127.0.0.1 --port <internal-port> --lowvram \
  > /opt/comfyui.log 2>&1 < /dev/null &
```

Use a dedicated port for each instance. Check the process, local endpoint, and logs:

```bash
ps -ef | grep '[m]ain.py'
curl -I http://127.0.0.1:<internal-port>/
tail -n 100 /opt/comfyui.log
```

For long-lived deployments, convert the verified launch command to a systemd unit. Do not create a systemd service until the manual launch has returned HTTP 200 and loaded all required custom nodes.

## 6. Nginx Public Access

Create a distinct route under an existing Nginx server block, preserving other locations. A typical authenticated ComfyUI path is:

```nginx
location /<public-path>/ {
    proxy_pass http://127.0.0.1:<internal-port>/;
    proxy_http_version 1.1;
    proxy_set_header Host $http_host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_read_timeout 3600;
    proxy_send_timeout 3600;
}
```

Set basic authentication at the server block or route level using a newly generated password. Do not store that password in the skill, a shell history artifact, a workflow, or a final response. Validate configuration before reload:

```bash
nginx -t
systemctl reload nginx
curl -I http://127.0.0.1:<nginx-port>/<public-path>/
```

If the provider requires separate port mapping or a tunnel, complete that provider-specific step first and test the mapped endpoint only after the local Nginx route returns a valid response.

## 7. First Workflow Verification

Perform the checks in this exact order to keep failures attributable:

1. Open `/object_info` and confirm every workflow node type exists.
2. Submit the workflow to `/prompt`; inspect `node_errors` immediately.
3. Use the minimum valid dimensions, frame count, and step count for the model.
4. While it runs, observe GPU memory and utilization:

```bash
watch -n 2 nvidia-smi
tail -f /opt/comfyui.log
```

5. Read `/history/<prompt_id>` to distinguish active execution, node failure, OOM, and successful output.
6. Confirm the output video is written under `output/` and is playable with `ffprobe`.

Do not report a community workflow as deployed merely because its graph imports. It is deployed only after a real output is created with the target GPU.

## 8. Recovery Rules

- A failed experimental instance should be stopped before retrying a competing H3 process.
- Preserve the instance directory, logs, and workflow JSON until the cause is identified.
- If a changed Nginx configuration results in a white page, test the backend loopback URL, then `nginx -t`, then browser network errors and WebSocket upgrade headers.
- If a model errors with OOM, record its peak GPU allocation, stop the process to release VRAM, and reduce only the setting that affects the failed stage. Do not assume smaller output resolution fixes text-encoder or model-load failures.
