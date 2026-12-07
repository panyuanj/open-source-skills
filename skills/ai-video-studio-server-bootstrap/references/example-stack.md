# Example stack inventory

This is an illustrative profile for planning. It does not describe any specific user or production server. Replace the hardware, paths, versions, nodes and services with values from the actual backup manifest.

## Example hardware and system

- Ubuntu 20.04.6 LTS
- NVIDIA GeForce RTX 3090, 24 GB VRAM
- NVIDIA driver 570.133.07
- ComfyUI commit observed: `d8e7bbc`
- Data layout: `/data` (200 GB disk) and `/data-extra` (250 GB partition)

## Core model inventory

| Purpose | Location | Approx. size | Keep for current chain |
|---|---|---:|---|
| H3 FL2VA | `/data/ComfyUI/models/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors` | 20 GB | yes |
| H3 Ref2VA | `/data/ComfyUI/models/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors` | 20 GB | yes for multi-reference / first-last |
| H3 text encoder | `/data/ComfyUI/models/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | 15 GB | yes |
| H3 video VAE | `/data/ComfyUI/models/vae/minimax_h3_video_vae_fp16.safetensors` | 4.9 GB | yes |
| H3 audio VAE | `/data/ComfyUI/models/vae/minimax_h3_audio_vae_fp32.safetensors` | 578 MB | yes |
| H3 8-step LoRA | `/data/ComfyUI/models/loras/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` | 1.9 GB | yes |
| Boogu Image full set | `/data-extra/boogu-image` | 20 GB | yes |
| Qwen Image Edit INT8 stack | `/data-extra/qwen-image-edit` | part of 50 GB | yes |
| Qwen Image Edit FP8 model | `/data-extra/qwen-image-edit/diffusion_models/qwen_image_edit_2511_fp8_e4m3fn_scaled.safetensors` | 20 GB | optional duplicate precision |
| Flux Klein full set | `/data-extra/flux2-klein` | 16 GB | optional legacy |
| GLM text model | `/data/llm/glm-4-9b-chat.Q4_K.gguf` | 5.9 GB | yes |

## Known interfaces and services

Example service layout; discover the actual service names and ports on the target host:

- `comfy-h3.service`: ComfyUI at `127.0.0.1:8190`, launched with `--lowvram`.
- `glm-llama.service`: CPU GLM through `llama_cpp.server`, loopback address `127.0.0.1:8080`, `--n_gpu_layers 0`.
- `ai-video-studio-lite.service`: Dockerized short-drama workbench.
- `open-webui.service`: local GLM chat interface at loopback port 3000.
- `invokeai-h3.service`: optional canvas interface.
- `workflowui.service`: optional ComfyUI interface.
- `nginx.service`: public reverse proxy and authentication layer.

Never copy service credentials or Nginx basic-auth files from the server into a skill. Recreate credentials on the new host.

## Custom nodes to retain

A workflow may require a subset of these custom nodes; discover and validate the actual dependency list from the workflow files:

```text
ComfyUI-AppBuilder
ComfyUI_IPAdapter_plus
ComfyUI-KJNodes
comfyui_layerstyle
ComfyUI-MiniMaxH3
comfyui-minimax-h3-audio-T8
ComfyUI-PT_H3ConcatAVLatent
ComfyUI-RHDeepcleaner
ComfyUI-VideoHelperSuite
kaytool
PromptQueueLoop
rgthree-comfy
shortdrama_review
t2movie_orchestrator
WorkflowUIPlugin
```

Retain them for workflow compatibility, but diagnose imports one package at a time. Do not install an unreviewed node merely to make an old workflow visually match a web site.

