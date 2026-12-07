# MiniMax H3 Compatibility Notes

## Model Set Used for Consumer-GPU ComfyUI

- Diffusion model: `minimax_h3_fl2va_pruned_int8_convrot.safetensors`
- Text encoder: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`
- Video VAE: `minimax_h3_video_vae_fp16.safetensors`
- Audio VAE: `minimax_h3_audio_vae_fp32.safetensors`
- Acceleration: a compatible H3 4- or 8-step Turbo LoRA, only when its workflow supports that exact LoRA format.

The GGUF Q4 text encoder used by some community graphs is a different model format, not a drop-in replacement for the NVFP4/AWQ encoder. Do not download it without first verifying the graph's loader and hardware fit.

## Observed 10GB Result

On an RTX 3080 10GB with 64GB system RAM, an isolated H3 Studio / T8 DualClock ComfyUI test used:

- `608x352`
- `39` frames, about 1.6 seconds
- `8` steps
- first-frame image-to-video
- `pruned_int8_convrot` plus the NVFP4/AWQ text encoder

With GPU VAE, the first-frame VAE encode failed with `CUDNN_STATUS_NOT_INITIALIZED`. With `--cpu-vae`, VAE encoding passed but H3 sampling reached roughly `9.8/10GB` and failed with CUDA OOM. Treat this as a failed fit for this exact hardware/software combination, not evidence that every advertised 8GB recipe works on all cards.

## 24GB Starting Point

For RTX 3090 24GB plus 64GB RAM, use a clean, isolated instance and start with the same core weights at 608x352 or 864x480, 4-8 steps, and a short image-to-video clip. Run a real peak-VRAM test before declaring 5+ second or higher-resolution operation usable.

H3 Studio's T8 repository is a broad third-party plugin, not a minimal sampler. It should be installed only in the isolated instance. The required VideoHelperSuite is needed for the panel's MP4 output node. Review startup logs and expose its web panel only after its core workflow completes successfully.

## Community Workflow Routing

- `ALPHA-T9-Q` advertises 16GB-friendly H3 image-to-video but requires an extra Q4 GGUF text encoder of about 18GB, a different loader, and Sol-Attention-related custom nodes. It is not a sensible first route for a 10GB GPU.
- KJ low-VRAM attention is a useful compatibility patch but cannot make H3 sampling fit when the base model's peak allocation exceeds VRAM.
- DiffSynth H3 NF4 is a separate console path and can be a viable short-video fallback on lower VRAM, but it does not replace a full ComfyUI image-to-video workflow.
