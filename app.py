from diffusers import StableDiffusionPipeline
import torch

print("Loading model...")

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5"
)

pipe = pipe.to("cpu")

print("Model loaded!")

# 👉 Take input from user
prompt = input("Enter your prompt: ")

print("Generating image...")

image = pipe(prompt, num_inference_steps=20).images[0]

image.save("output.png")

print("Done! Image saved as output.png")