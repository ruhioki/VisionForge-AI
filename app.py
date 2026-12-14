"""Interactive Streamlit interface for VisionForge AI."""

from __future__ import annotations

import io

import cv2
import numpy as np
import streamlit as st
from PIL import Image

st.set_page_config(page_title="VisionForge AI", page_icon="🔎", layout="wide")

st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp {
  background:
    radial-gradient(ellipse at 12% 0%, rgba(84, 111, 255, .13), transparent 34%),
    radial-gradient(ellipse at 92% 4%, rgba(92, 225, 211, .09), transparent 28%),
    #080b12;
}
.block-container { max-width: 1440px; padding-top: 2.1rem; padding-bottom: 3rem; }
[data-testid="stHeader"] { background: rgba(8, 11, 18, .72); }
.vf-hero {
  position: relative; overflow: hidden; padding: 2rem 2.1rem; margin: .3rem 0 1.6rem;
  border: 1px solid rgba(149, 167, 206, .19); border-radius: 24px;
  background: linear-gradient(125deg, rgba(23, 33, 54, .96), rgba(13, 18, 30, .94));
  box-shadow: 0 24px 70px rgba(0,0,0,.22);
}
.vf-hero:after {
  content: ""; position: absolute; width: 300px; height: 300px; right: -95px; top: -170px;
  border-radius: 50%; background: rgba(103, 167, 255, .17); filter: blur(24px);
  animation: vf-drift 8s ease-in-out infinite alternate; pointer-events: none;
}
.vf-kicker { color: #78e5d7; font-size: .72rem; letter-spacing: .19em; font-weight: 800; text-transform: uppercase; }
.vf-title { font-size: clamp(2rem, 5vw, 3.4rem); font-weight: 760; line-height: 1.02; letter-spacing: -.065em; margin: .7rem 0; color: #f4f7ff; }
.vf-title span { color: #91b8ff; }
.vf-copy { max-width: 720px; color: #a9b5cc; font-size: 1rem; line-height: 1.7; margin: 0; }
div[data-testid="stFileUploader"], div[data-testid="stSelectbox"], div[data-testid="stSlider"] { border-radius: 14px; }
div[data-testid="stFileUploader"] section { border: 1px dashed rgba(120, 165, 235, .42); border-radius: 16px; background: rgba(18, 28, 46, .5); }
div[data-testid="stButton"] > button, div[data-testid="stDownloadButton"] > button {
  border-radius: 11px; border: 1px solid rgba(145,184,255,.35); transition: transform .2s ease, border-color .2s ease, box-shadow .2s ease;
}
div[data-testid="stButton"] > button:hover, div[data-testid="stDownloadButton"] > button:hover {
  transform: translateY(-1px); border-color: #91b8ff; box-shadow: 0 8px 26px rgba(75,130,225,.12);
}
div[data-testid="stImage"] img { border-radius: 14px; }
div[data-testid="stExpander"] { border: 1px solid rgba(149,167,206,.18); border-radius: 14px; background: rgba(16,22,35,.5); }
div[data-testid="stAlert"] { border-radius: 12px; }
hr { border-color: rgba(149,167,206,.15); }
@keyframes vf-drift { from { transform: translate3d(0,0,0) scale(.95); } to { transform: translate3d(-24px,20px,0) scale(1.08); } }
@media (prefers-reduced-motion: reduce) { *, *:before, *:after { animation: none !important; transition: none !important; } }
@media (max-width: 640px) { .block-container { padding: 1rem .8rem 2rem; } .vf-hero { padding: 1.35rem; border-radius: 18px; } }
</style>
<div class="vf-hero">
  <div class="vf-kicker">Computer vision studio · OpenCV</div>
  <div class="vf-title">VisionForge <span>AI</span></div>
  <p class="vf-copy">
    Explore the pixels. Understand the patterns. Upload an image, tune a classical vision operation,
    compare the result, and export a clean PNG. Processing runs in this app session.
  </p>
</div>
""", unsafe_allow_html=True)

uploaded = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg", "bmp", "webp"])

if uploaded is None:
    st.info("Upload an image to get started. Your image is processed in this session and is not uploaded to a VisionForge server.")
    st.stop()

raw = np.frombuffer(uploaded.getvalue(), dtype=np.uint8)
image = cv2.imdecode(raw, cv2.IMREAD_COLOR)
if image is None:
    st.error("OpenCV could not read this file. Try a valid PNG, JPEG, BMP, or WebP image.")
    st.stop()

height, width = image.shape[:2]
left, right = st.columns(2)
with left:
    st.subheader("Original")
    st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), use_container_width=True)
    st.caption(f"{width} × {height} pixels · {uploaded.type or 'image'}")
with right:
    st.subheader("Processed result")
    operation = st.selectbox(
        "Operation",
        ["Grayscale", "Canny edges", "Gaussian blur", "Sharpen", "Binary threshold", "RGB histogram"],
    )

    if operation == "Canny edges":
        low = st.slider("Lower threshold", 0, 255, 100)
        high = st.slider("Upper threshold", 0, 255, 200)
        if low >= high:
            st.warning("The upper threshold should be greater than the lower threshold.")
            st.stop()
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        softened = cv2.GaussianBlur(gray, (5, 5), 0)
        result = cv2.Canny(softened, low, high)
        preview = result
    elif operation == "Grayscale":
        result = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        preview = result
    elif operation == "Gaussian blur":
        strength = st.slider("Blur strength", 1, 25, 5, step=2)
        result = cv2.GaussianBlur(image, (strength, strength), 0)
        preview = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    elif operation == "Sharpen":
        strength = st.slider("Sharpen strength", 0.5, 3.0, 1.0, step=0.25)
        blurred = cv2.GaussianBlur(image, (0, 0), 3)
        result = cv2.addWeighted(image, 1.0 + strength, blurred, -strength, 0)
        preview = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    elif operation == "Binary threshold":
        threshold = st.slider("Threshold", 0, 255, 127)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        _, result = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY)
        preview = result
    else:
        colors = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        histogram = np.zeros((300, 512, 3), dtype=np.uint8)
        for channel, color in enumerate(((255, 0, 0), (0, 255, 0), (0, 0, 255))):
            values = cv2.calcHist([colors], [channel], None, [256], [0, 256])
            cv2.normalize(values, values, 0, 280, cv2.NORM_MINMAX)
            points = np.int32(np.column_stack((np.arange(256) * 2, 299 - values.ravel())))
            cv2.polylines(histogram, [points], False, color, 2)
        result = cv2.cvtColor(histogram, cv2.COLOR_RGB2BGR)
        preview = histogram

    st.image(preview, use_container_width=True)
    output = io.BytesIO()
    Image.fromarray(result if result.ndim == 2 else cv2.cvtColor(result, cv2.COLOR_BGR2RGB)).save(output, format="PNG")
    st.download_button(
        "Download result as PNG",
        data=output.getvalue(),
        file_name="visionforge-result.png",
        mime="image/png",
        use_container_width=True,
    )

with st.expander("Image details"):
    st.json(
        {
            "filename": uploaded.name,
            "width": width,
            "height": height,
            "channels": int(image.shape[2]),
            "file_size_bytes": len(uploaded.getvalue()),
            "operation": operation,
        }
    )

st.caption("VisionForge AI · Classical image processing runs locally in this Streamlit process. Results depend on image content and selected parameters.")
