import streamlit as st
from diffusers import StableDiffusionPipeline
import torch

st.set_page_config(page_title="AI Image Generator", layout="centered")

st.title("🎨 AI Image Generator")
st.write("Type anything and generate AI images!")

@st.cache_resource
def load_model():
    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5"
    )
    pipe = pipe.to("cpu")
    return pipe

pipe = load_model()

prompt = st.text_input("Enter your prompt:")

if st.button("Generate Image"):
    if prompt:
        with st.spinner("Generating... ⏳"):
            image = pipe(prompt, num_inference_steps=20).images[0]

            st.image(image, caption="Generated Image")

            # Download button
            import io
            buf = io.BytesIO()
            image.save(buf, format="PNG")

            st.download_button(
                label="Download Image",
                data=buf.getvalue(),
                file_name="ai_image.png",
                mime="image/png"
            )
    else:
        st.warning("Please enter a prompt!")