# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 14:46:26 2025

@author: admin
"""

import streamlit as st
from PIL import Image

# ---- Streamlit page config ----
st.set_page_config(
    page_title="Bajaj AI Marketing Generator",
    layout="wide",
    page_icon="🏍️"
)

# ---- Custom CSS ----
st.markdown("""
<style>
/* Body */
body {
    background-color: #0a0a0a;
    color: #ffffff;
    font-family: 'Arial', sans-serif;
}

/* Heading */
.heading {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    margin-bottom: 20px;
    color: #FF4500;
}

/* Generate button */
.stButton>button {
    background-color: #ff0000;
    color: white;
    font-size: 20px;
    font-weight: bold;
    border-radius: 12px;
    padding: 12px 25px;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #e60000;
    transform: scale(1.05);
}

/* Center content */
.center-content {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin-top: 20px;
}

/* Uploaded product preview */
.product-preview {
    width: 200px;
    margin-top: 10px;
    border-radius: 10px;
    border: 2px solid #ffffff33;
}

/* Sidebar elements */
.sidebar .stFileUploader>div>div {
    background-color: #1a1a1a;
    border-radius: 8px;
    padding: 5px;
}
.sidebar .stFileUploader>div>div:hover {
    background-color: #333333;
    color: yellow;
}
.sidebar .stSelectbox select {
    background-color: #1a1a1a;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---- Heading (slightly top) ----
st.markdown("""
<div class="heading" style="margin-top:10px; margin-bottom:15px;">
     Bajaj Marketing Image Generator
</div>
""", unsafe_allow_html=True)

# ---- Top-wide Bajaj logo ----
st.image("bajaj-logo-01.jpg", width=450)  # use relative path

# ---- Sidebar: Company logo, country dropdown, image upload ----
st.sidebar.image("aispry.png", width=150)  # relative path

st.sidebar.header("🌍 Target Country")
countries = ["India", "USA", "UK", "Germany", "France", "Brazil", "Japan", "Australia", "UAE", "South Africa"]
country = st.sidebar.selectbox("Country", countries)

st.sidebar.markdown("### 📸 Upload Product Image")
uploaded_image = st.sidebar.file_uploader("", type=["jpg","jpeg","png"])

# ---- Center: Marketing prompt ----
st.markdown('<div class="center-content">', unsafe_allow_html=True)
prompt = st.text_area(
    "✍️ Enter Marketing Prompt",
    "A stunning Bajaj Pulsar 125 ad with futuristic city background",
    height=150
)

# Preview uploaded product image (small)
if uploaded_image:
    product_img = Image.open(uploaded_image)
    st.image(product_img, caption="Uploaded Product", width=200)

# ---- Generate Button ----
if st.button("🎨 Generate Marketing Image"):
    st.success(f"Generating image for {country} market with prompt:\n\n{prompt}")
    # Placeholder for generated image
    st.image("https://via.placeholder.com/600x400?text=Generated+Marketing+Image", caption="Generated Marketing Image", use_column_width=True)

st.markdown('</div>', unsafe_allow_html=True)
