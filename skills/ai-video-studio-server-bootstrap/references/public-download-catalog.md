# Example public download catalog

Use this as a starting point only when the chosen workflows require these models. Verify current publisher listings, filenames, licenses and checksums. This package includes instructions only, not model weights, private workflows, application data or credentials.

## Download method

Install the Hugging Face command-line client in the environment responsible for model acquisition. For slow or interrupted routes, use its cache/resume behavior and configure an approved mirror only when the user has chosen one.

```bash
hf download <publisher/repository> <remote-file> --local-dir <destination>
```

Do not use `git clone` to fetch model weights. Do not place a model into a random category merely because ComfyUI can see it; preserve the directory category used by the workflow.

## H3 video set — required

Repository: `Comfy-Org/MiniMax-H3`

| Local destination | Required file |
|---|---|
| `/data/ComfyUI/models/diffusion_models/` | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` |
| `/data/ComfyUI/models/diffusion_models/` | `minimax_h3_ref2va_pruned_int8_convrot.safetensors` |
| `/data/ComfyUI/models/text_encoders/` | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` |
| `/data/ComfyUI/models/vae/` | `minimax_h3_video_vae_fp16.safetensors` |
| `/data/ComfyUI/models/vae/` | `minimax_h3_audio_vae_fp32.safetensors` |
| `/data/ComfyUI/models/loras/` | `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` |

Use FL2VA for single first-frame I2VA; use Ref2VA only for first/last or multi-reference workflows. The text encoder and both VAEs are shared prerequisites. Do not substitute similarly named H3 quantizations without changing and validating the workflow.

## Image models

| Stack | Public source family | Required local directory | Notes |
|---|---|---|---|
| Qwen Image Edit 2511 | Official Qwen / Comfy-Org Qwen Image Edit 2511 release | `/data-extra/qwen-image-edit/{diffusion_models,text_encoders,vae,loras}` | Restore the INT8 `qwen_image_edit_2511_int8_convrot.safetensors` path first; FP8 is optional duplicate precision. Keep its 7B vision text encoder, VAE and the two established LoRAs alongside it. |
| Boogu scene image | `Comfy-Org/z_image_turbo` release used by the restored Boogu workflow | `/data-extra/boogu-image/{diffusion_models,text_encoders,vae}` | Match `boogu_image_turbo_fp8_scaled.safetensors`, `qwen3vl_8b_fp8_scaled.safetensors`, and `flux1_vae_bf16.safetensors` exactly. Verify workflow model dropdowns after download. |
| Flux Klein (optional legacy) | `Comfy-Org/flux2-klein-4B` plus its VAE release | `/data-extra/flux2-klein/{diffusion_models,text_encoders,vae}` | Only download if an old Klein workflow is needed. |

Model publishers occasionally rename paths. If a listed exact file is not present in the official repository, stop and compare the release file listing with the restored workflow before downloading a replacement. Do not quietly use a differently quantized file.

## Local GLM text model

Restore a public GGUF release of `GLM-4-9B-Chat` matching `glm-4-9b-chat.Q4_K.gguf` into `/data/llm/`. Run it through `llama_cpp.server`; use `--n_gpu_layers 0` while ComfyUI/H3 is active. Inspect the actual backup manifest to determine whether the application adapters, configuration and this model are present.

## Public applications and repositories

These public source revisions are examples, not universal version recommendations. Select revisions compatible with the actual backup:

- ComfyUI: `https://github.com/Comfy-Org/ComfyUI.git`, source revision `d8e7bbc9d586d95f758d6b0ed23d519088be578a`.
- WorkflowUI: `https://github.com/jimpi-dev/WorkflowUI.git`, source revision `ee944cdc6a017e01e6931d28b907ce2b4bb72f13`.
- MiniMax H3 drama examples: `https://github.com/chiphoton/MiniMax-H3-Codex-Drama.git`, source revision `63a65c51afe7f3d7f96aa38fc5d63db5650f5ab1`.
- Community t2v movies examples: `https://github.com/SuShuheng/comfyui-t2v-movies-workflow.git`, source revision `0ecd88f22e60e833b6375aeeefa9056d938f7f87`.

If the backup contains modified custom nodes, preserve those changes and reinstall their declared Python requirements. Otherwise use compatible upstream releases required by the actual workflows.
