#!/usr/bin/env bash
# Read-only verification for a restored AI video studio server.
set -u

if [[ "${1:-}" == "--help" ]]; then
  printf '%s\n' 'Read-only asset checks for the example video-studio profile.' \
    'Usage: COMFY_ROOT=/data/ComfyUI LLM_ROOT=/data/llm EXTRA_ROOT=/data-extra bash verify_restore.sh' \
    'Optional: COMFY_PORT=8190 COMFY_SERVICE=comfy-h3 LLM_SERVICE=glm-llama STUDIO_SERVICE=ai-video-studio-lite' \
    'Adapt the expected model inventory to your actual backup before running; no inference test is performed.'
  exit 0
fi
COMFY_ROOT="${COMFY_ROOT:-/data/ComfyUI}"
LLM_ROOT="${LLM_ROOT:-/data/llm}"
EXTRA_ROOT="${EXTRA_ROOT:-/data-extra}"
COMFY_PORT="${COMFY_PORT:-8190}"
COMFY_SERVICE="${COMFY_SERVICE:-comfy-h3}"
LLM_SERVICE="${LLM_SERVICE:-glm-llama}"
STUDIO_SERVICE="${STUDIO_SERVICE:-ai-video-studio-lite}"

show() { printf '\n== %s ==\n' "$1"; }
missing=0

show "OS and GPU"
. /etc/os-release 2>/dev/null && printf '%s\n' "${PRETTY_NAME:-unknown OS}"
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader 2>/dev/null || echo "GPU query unavailable"

show "Disk space"
df -hT / "$COMFY_ROOT" "$EXTRA_ROOT" 2>/dev/null || df -hT

show "Required model files"
required=(
  "$COMFY_ROOT/models/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors"
  "$COMFY_ROOT/models/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors"
  "$COMFY_ROOT/models/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
  "$COMFY_ROOT/models/vae/minimax_h3_video_vae_fp16.safetensors"
  "$COMFY_ROOT/models/vae/minimax_h3_audio_vae_fp32.safetensors"
  "$LLM_ROOT/glm-4-9b-chat.Q4_K.gguf"
  "$EXTRA_ROOT/boogu-image/diffusion_models/boogu_image_turbo_fp8_scaled.safetensors"
  "$EXTRA_ROOT/qwen-image-edit/diffusion_models/qwen_image_edit_2511_int8_convrot.safetensors"
)
for f in "${required[@]}"; do
  if [[ -f "$f" ]]; then
    printf 'FOUND   %s (%s)\n' "$f" "$(du -h "$f" | awk '{print $1}')"
  else
    printf 'MISSING %s\n' "$f"
    missing=1
  fi
done

show "Workflow and project directories"
for d in "$COMFY_ROOT/user/default/workflows" "$COMFY_ROOT/custom_nodes" "$EXTRA_ROOT/ai-video-studio"; do
  [[ -d "$d" ]] && printf 'FOUND   %s (%s)\n' "$d" "$(du -sh "$d" | awk '{print $1}')" || { printf 'MISSING %s\n' "$d"; missing=1; }
done

show "Service status"
for svc in "$COMFY_SERVICE" "$LLM_SERVICE" "$STUDIO_SERVICE" nginx; do
  systemctl is-active "$svc.service" 2>/dev/null | awk -v s="$svc" '{print s ": " $0}'
done

show "Listening local ports"
ss -ltnp 2>/dev/null | awk -v port="$COMFY_PORT" '$4 ~ (":" port "$") || $4 ~ /:(8080|3000|80|443)$/ {print}' || true

if [[ "$missing" -eq 0 ]]; then
  echo "Verification passed: core assets are present. Run live generation tests separately."
else
  echo "Verification incomplete: one or more core assets are absent."
fi
exit "$missing"
