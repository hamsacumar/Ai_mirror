import torch
import cv2
import numpy as np
from PIL import Image
from diffusers import StableDiffusionInpaintPipeline

# 🔥 SMALL + SAFE MODEL FOR 4GB GPU
pipe = StableDiffusionInpaintPipeline.from_pretrained(
    "runwayml/stable-diffusion-inpainting",
    torch_dtype=torch.float16,
)

# 🔥 MEMORY OPTIMIZATION (CRITICAL for RTX 3050)
pipe.enable_attention_slicing()
pipe.enable_vae_slicing()
pipe.enable_model_cpu_offload()   # VERY IMPORTANT

pipe.to("cuda")

def generate_hair_image(frame, mask, hairstyle: str):

    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    mask_image = Image.fromarray(mask).convert("L")

    prompt = f"""
    realistic human hairstyle,
    {hairstyle},
    professional haircut,
    sharp hair edges,
    natural lighting,
    ultra realistic,
    high detail hair texture
    """

    negative_prompt = """
    blurry, fake hair, deformed face, bad quality, cartoon, watermark
    """

    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        image=image,
        mask_image=mask_image,
        strength=0.75,
        guidance_scale=7.5
    ).images[0]

    return cv2.cvtColor(np.array(result), cv2.COLOR_RGB2BGR)