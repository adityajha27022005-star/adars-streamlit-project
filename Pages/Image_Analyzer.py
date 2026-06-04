import streamlit as st
import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Image Analyzer", page_icon="🖼️", layout="wide")

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

st.title("🖼️ Fake Image Analyzer")
st.markdown("Upload an image to detect manipulation, deepfakes, and misinformation.")

# File uploader
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "webp"])

if uploaded_file is not None and api_key:
    # Display image
    image = Image.open(uploaded_file)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📸 Uploaded Image")
        st.image(image, use_container_width=True)
        
        # Image metadata
        st.markdown("### 📋 Image Details")
        st.write(f"**Format:** {image.format}")
        st.write(f"**Size:** {image.size}")
        st.write(f"**Mode:** {image.mode}")
    
    with col2:
        st.subheader("🔍 AI Analysis")
        
        with st.spinner("Analyzing image with Gemini 2.5 Flash..."):
            try:
                # CHANGED: gemini-2.5-pro → gemini-2.5-flash
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                prompt = """Analyze this image for signs of manipulation, deepfakes, or misinformation. 
                Provide a detailed report including:
                
                1. **Authenticity Verdict**: Real / Fake / Manipulated / Uncertain
                2. **Confidence Level**: Percentage
                3. **Visual Analysis**: 
                   - Check for unnatural lighting/shadows
                   - Look for edge inconsistencies
                   - Detect facial anomalies (if people present)
                   - Check for watermark/source manipulation
                4. **Technical Indicators**:
                   - Compression artifacts
                   - Clone stamp detection
                   - Unnatural blending
                5. **Context Assessment**: Is the image being used out of context?
                6. **Recommendations**: How to verify further
                
                Be thorough and specific in your analysis."""
                
                response = model.generate_content([prompt, image])
                analysis = response.text
                
                st.success("✅ Analysis Complete!")
                st.markdown(analysis)
                
                # Verdict indicator
                if "fake" in analysis.lower() or "manipulated" in analysis.lower():
                    st.error("🚨 WARNING: Potential Fake/Manipulated Image Detected!")
                elif "real" in analysis.lower() or "authentic" in analysis.lower():
                    st.success("✅ Image appears to be authentic")
                else:
                    st.warning("⚠️ Unable to determine authenticity with certainty")
                    
            except Exception as e:
                st.error(f"❌ Error analyzing image: {str(e)}")
    
    # Additional tools
    st.markdown("---")
    st.subheader("🛠️ Additional Verification Tools")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**Reverse Image Search**\nUse Google Images or TinEye to find original source")
    
    with col2:
        st.info("**EXIF Data Check**\nCheck metadata for editing software traces")
    
    with col3:
        st.info("**Source Verification**\nVerify the image origin and context")

elif not api_key:
    st.error("Please set your GEMINI_API_KEY in the .env file to use the Image Analyzer.")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About Image Analysis")
    st.info("""
    Our AI analyzes images for:
    - Deepfake detection
    - Photoshop manipulation
    - Context misrepresentation
    - Visual inconsistencies
    """)
    
    st.markdown("### 📝 Supported Formats")
    st.markdown("- JPG/JPEG\n- PNG\n- WebP")
    
    st.markdown("### ⚠️ Limitations")
    st.warning("""
    - AI analysis is not 100% accurate
    - Advanced deepfakes may evade detection
    - Always verify with multiple sources
    """)