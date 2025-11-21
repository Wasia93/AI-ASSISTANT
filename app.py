import streamlit as st
from openai import OpenAI
import os
from PIL import Image

# Set your OpenAI API Key directly or via .env
openai = OpenAI(api_key="your_openai_api_key_here")  # <-- Replace with your actual key

# Page config
st.set_page_config(layout="wide")

# Custom CSS
st.markdown("""
    <style>
        [data-testid="stSidebar"], .stDeployButton { display: none; }
        .block-container {
            padding-top: 0rem;
        }
        body {
            margin: 0;
        }
        .main {
            background-image: url('https://static.vecteezy.com/system/resources/previews/038/812/704/non_2x/ai-generated-beautiful-background-for-beauty-salon-advertising-free-photo.jpeg');
            background-size: cover;
            background-position: center;
            color: white;
            font-weight: bold;
        }
        h1, h2, h3, h4 {
            color: white;
            font-weight: bold;
        }
        .scroll-box {
            height: 600px;
            overflow-y: auto;
            padding: 1rem;
            background-color: rgba(0,0,0,0.5);
            border-radius: 10px;
        }
        input, textarea, .stTextInput > div > div > input {
            background-color: #111;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

# Title


st.markdown("<h1 style='text-align:center;'>💄 AI Beauty Assistant</h1>", unsafe_allow_html=True)

# Email Collection
with st.form("email_form"):
    st.write("📧 Enter your email to receive personalized beauty recommendations:")
    email = st.text_input("Email")
    submitted = st.form_submit_button("Submit")
    if submitted and email:
        st.success(f"Thanks! You’ll receive updates at {email}.")

# Main Assistant
choice = st.radio("What would you like to discuss?", ["Skincare", "Makeup"], horizontal=True)

with st.container():
    with st.container():
        if choice == "Skincare":
            st.subheader("🧴 Skincare Assistant")
            skin_type = st.selectbox("Select your skin type:", ["Dry", "Oily", "Combination", "Normal", "Sensitive"])
            skin_issues = st.text_area("Describe your skin concerns:")
            if st.button("Get Skincare Recommendation"):
                # AI response (dummy for now)
                st.info(f"Based on your input, here are recommended products and routines for {skin_type} skin dealing with '{skin_issues}'.")
                st.markdown("- Use gentle cleanser like CeraVe.\n- Apply hyaluronic acid for hydration.\n- Use sunscreen daily.")

        else:
            st.subheader("💋 Makeup Assistant")
            skin_type = st.selectbox("Select your skin type:", ["Dry", "Oily", "Combination", "Normal"])
            skin_color = st.text_input("Enter your skin tone (e.g., Fair, Wheatish, Medium, Deep):")
            uploaded_image = st.file_uploader("Upload your selfie for shade matching (optional)", type=["jpg", "jpeg", "png"])
            if st.button("Get Makeup Recommendation"):
                if uploaded_image:
                    image = Image.open(uploaded_image)
                    st.image(image, caption="Uploaded Image", use_column_width=True)
                    st.success("Analyzing image...")
                st.info("Recommended foundation shades:\n- Maybelline Fit Me 128\n- Huda Beauty Faux Filter 300G\n")
                st.markdown("💡 You can buy from:\n- [The Vault](https://thevault.pk)\n- [Lifector](https://www.lifector.com)\n- [Cosmeticholic](https://www.cosmeticholic.com)")

# WhatsApp Link
st.markdown("""
    <hr>
    <p style='text-align:center;'>
    📱 <b>Need live help?</b><br>
    <a href="https://wa.me/923413157159" target="_blank">
    <button style='padding:10px 20px; background-color:green; color:white; border:none; border-radius:5px;'>Chat on WhatsApp</button></a>
    </p>
""", unsafe_allow_html=True)

# Link Preview for Sharing
st.markdown("""
    <div style='text-align:center; margin-top: 2rem;'>
        <h4>✨ Share This Assistant</h4>
        <p>Link Preview for Instagram Bio / LinkedIn:</p>
        <code>https://yourdomain.com/ai-beauty-assistant</code>
    </div>
""", unsafe_allow_html=True)
