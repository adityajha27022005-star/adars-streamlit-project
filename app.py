import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Fake News Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark Mode Compatible CSS - NO hardcoded colors
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 3rem;
        opacity: 0.8;
    }
    .feature-card {
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #FF4B4B;
        margin-bottom: 1rem;
        background-color: rgba(128, 128, 128, 0.1);
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3rem;
        font-weight: bold;
    }
    /* Fix for dark mode text */
    .stMarkdown, .stText, p, h1, h2, h3, h4 {
        color: inherit !important;
    }
    </style>
""", unsafe_allow_html=True)

# Main Header
st.markdown('<div class="main-header">🔍 Fake News Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Powered Fact-Checking & Misinformation Detection</div>', unsafe_allow_html=True)

# Check API Key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.warning("⚠️ Please set your GEMINI_API_KEY in the .env file")
    with st.expander("How to setup API Key"):
        st.code("""
# Create a .env file:
GEMINI_API_KEY=your_api_key_here
        """)
else:
    st.success("✅ API Key loaded successfully")

# Navigation using native Streamlit components
st.markdown("---")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🤖 AI Fact Bot", use_container_width=True):
        st.switch_page("pages/AI_Fact_Bot.py")

with col2:
    if st.button("🖼️ Image Analyzer", use_container_width=True):
        st.switch_page("pages/Image_Analyzer.py")

with col3:
    if st.button("📝 Text Analyzer", use_container_width=True):
        st.switch_page("pages/Text_Analyzer.py")

with col4:
    if st.button("📊 Trending Myths", use_container_width=True):
        st.switch_page("pages/Trending_Myths.py")

with col5:
    if st.button("🔗 URL Analyzer", use_container_width=True):
        st.switch_page("pages/URL_Analyzer.py")

# Dashboard Overview
st.markdown("---")
st.subheader("📊 Dashboard Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Articles Analyzed", value="1,247", delta="+12")
with col2:
    st.metric(label="Fake News Detected", value="342", delta="+5")
with col3:
    st.metric(label="Accuracy Rate", value="94.5%", delta="+0.3%")

# Features Section
st.markdown("---")
st.subheader("🚀 Features")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### 🤖 AI Fact Bot")
        st.write("Chat with AI to verify facts and get instant answers about news authenticity.")
    
    with st.container(border=True):
        st.markdown("### 🖼️ Image Analyzer")
        st.write("Detect fake images, deepfakes, and manipulated visual content using AI.")
    
    with st.container(border=True):
        st.markdown("### 📝 Text Analyzer")
        st.write("Analyze news articles and text content for misinformation patterns.")

with col2:
    with st.container(border=True):
        st.markdown("### 📊 Trending Myths")
        st.write("Discover and debunk currently trending fake news and myths.")
    
    with st.container(border=True):
        st.markdown("### 🔗 URL Analyzer")
        st.write("Check website credibility and analyze news sources for reliability.")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <p>Powered by Google Gemini 2.5 | Built with Streamlit</p>
        <p>© 2026 Fake News Analyzer Project</p>
    </div>
""", unsafe_allow_html=True)