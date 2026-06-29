#!/usr/bin/env python3
"""用 SD 生成 4 张发布预览封面"""
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from pathlib import Path

device = "mps" if torch.backends.mps.is_available() else "cpu"
dtype = torch.float16 if device == "mps" else torch.float32
model_path = "/Users/qy/ComfyUI-Shared/models/checkpoints/v1-5-pruned-emaonly-fp16.safetensors"
out_dir = Path("/Users/qy/CodeBuddy/Claw/outputs/lora_release/preview_girl")
out_dir.mkdir(parents=True, exist_ok=True)

print(f"设备: {device}")
pipe = StableDiffusionPipeline.from_single_file(
    model_path, torch_dtype=dtype, safety_checker=None
).to(device)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)

prompts = [
    "portrait of a beautiful Chinese woman, photorealistic, detailed face, natural lighting, high quality, 8k",
    "beautiful Chinese actress portrait, soft lighting, detailed facial features, professional photography",
    "a stunning Chinese woman with long hair, elegant, photorealistic portrait, cinematic lighting",
    "close-up portrait of a beautiful Asian woman, natural makeup, detailed eyes, high fashion photography",
]
negative = "blurry, low quality, cartoon, anime, deformed, bad anatomy, watermark"

for i, p in enumerate(prompts):
    img = pipe(prompt=p, negative_prompt=negative,
               num_inference_steps=20, guidance_scale=7.5).images[0]
    path = out_dir / f"preview_girl_{i+1}.png"
    img.save(path)
    print(f"  [{i+1}/4] {path.name}")

print(f"\n完成！输出: {out_dir}")
