import io
import cv2
import numpy as np
import streamlit as st
from PIL import Image
from image_ops import resize_images, arithmetic_operation

st.set_page_config(page_title="OpenCV Image Arithmetic Studio",
                   page_icon="🖼️", layout="wide")

st.title("OpenCV Image Arithmetic Studio")
st.caption("Interactive computer vision workbench")

with st.sidebar:
    st.header("Processing Settings")
    operation = st.selectbox(
        "Operation", ["Addition", "Subtraction", "Multiplication", "Blending"]
    )
    width = st.slider("Output width", 128, 1024, 512, 64)
    height = st.slider("Output height", 128, 1024, 512, 64)
    alpha = st.slider("Image 1 contribution", 0.0, 1.0, 0.5, 0.05) \
        if operation == "Blending" else 0.5

c1, c2 = st.columns(2)
with c1:
    file1 = st.file_uploader("Upload Image 1", ["png", "jpg", "jpeg"])
with c2:
    file2 = st.file_uploader("Upload Image 2", ["png", "jpg", "jpeg"])

def load_image(upload):
    image = Image.open(io.BytesIO(upload.getvalue())).convert("RGB")
    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

if file1 and file2:
    try:
        a, b = resize_images(load_image(file1), load_image(file2), width, height)
        result = arithmetic_operation(a, b, operation, alpha)

        st.subheader("Processing Results")
        columns = st.columns(3)
        for column, image, label in zip(
            columns, [a, b, result], ["Image 1", "Image 2", "Result"]
        ):
            column.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
                         caption=label, use_container_width=True)

        ok, encoded = cv2.imencode(".png", result)
        if ok:
            st.download_button(
                "Download Processed Image",
                encoded.tobytes(),
                file_name=f"{operation.lower()}_result.png",
                mime="image/png"
            )
        st.success(f"{operation} completed successfully.")
    except Exception as error:
        st.error(f"Processing failed: {error}")
else:
    st.info("Upload two images to begin.")

st.caption("Python | OpenCV | NumPy | Streamlit")
