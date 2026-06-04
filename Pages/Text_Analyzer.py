import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Text Analyzer", page_icon="📝", layout="wide")

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

st.title("📝 Text News Analyzer")
st.markdown("Paste news articles or text to analyze for misinformation and bias.")

# Input methods
input_method = st.radio("Choose input method:", ["Paste Text", "Type Text"], horizontal=True)

text_input = ""

if input_method == "Paste Text":
    text_input = st.text_area("Paste news article or text here:", height=300, placeholder="Paste the full article text here...")
else:
    text_input = st.text_input("Enter text to analyze:", placeholder="Enter a headline, claim, or short text...")

if text_input and api_key:
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 Input Text")
        with st.expander("Show full text"):
            st.write(text_input)
        
        # Text statistics
        word_count = len(text_input.split())
        char_count = len(text_input)
        
        st.markdown("### 📊 Text Statistics")
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Words", word_count)
        col_b.metric("Characters", char_count)
        col_c.metric("Sentences", text_input.count('.') + text_input.count('!') + text_input.count('?'))
    
    with col2:
        st.subheader("🔍 AI Analysis Results")
        
        with st.spinner("Analyzing text with Gemini 2.5 Flash..."):
            try:
                # CHANGED: gemini-2.5-pro → gemini-2.5-flash
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                prompt = f"""Analyze the following text for misinformation, bias, and factual accuracy. 
                Provide a comprehensive report:
                
                1. **Credibility Score**: Rate from 0-100%
                2. **Verdict**: Real News / Fake News / Misleading / Satire / Opinion
                3. **Fact-Check Analysis**:
                   - Identify specific claims
                   - Check factual accuracy of each claim
                   - Note any unsupported assertions
                4. **Bias Detection**:
                   - Political bias (Left/Center/Right)
                   - Emotional manipulation techniques
                   - Loaded language usage
                5. **Source Quality Assessment**:
                   - Check for citations
                   - Evaluate source credibility
                   - Identify anonymous sources
                6. **Writing Style Analysis**:
                   - Sensationalism level
                   - Clickbait indicators
                   - Professional journalism standards
                7. **Red Flags**: List suspicious elements
                8. **Recommendations**: How to verify this information
                
                Text to analyze:
                {text_input}
                
                Provide detailed, actionable analysis."""
                
                response = model.generate_content(prompt)
                analysis = response.text
                
                st.success("✅ Analysis Complete!")
                st.markdown(analysis)
                
                # Credibility meter
                if "credibility" in analysis.lower() or "score" in analysis.lower():
                    try:
                        import re
                        score_match = re.search(r'(\d{1,3})%', analysis)
                        if score_match:
                            score = int(score_match.group(1))
                            st.progress(score / 100, text=f"Credibility Score: {score}%")
                    except:
                        pass
                
            except Exception as e:
                st.error(f"❌ Error analyzing text: {str(e)}")
    
    # Action buttons
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Re-analyze", use_container_width=True):
            st.rerun()
    
    with col2:
        if st.button("📋 Copy Analysis", use_container_width=True):
            st.info("Analysis copied to clipboard (simulated)")
    
    with col3:
        if st.button("📤 Share Report", use_container_width=True):
            st.info("Sharing functionality would be implemented here")

elif not api_key:
    st.error("Please set your GEMINI_API_KEY in the .env file to use the Text Analyzer.")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About Text Analysis")
    st.info("""
    Our AI analyzes text for:
    - Factual accuracy
    - Political bias
    - Sensationalism
    - Source credibility
    - Writing quality
    """)
    
    st.markdown("### 🚩 Common Red Flags")
    st.markdown("""
    - ALL CAPS headlines
    - Excessive exclamation marks
    - No author attribution
    - Missing publication date
    - Unverified claims
    """)
    
    st.markdown("### 💡 Tips")
    st.markdown("""
    - Paste full articles for best results
    - Include headlines for context
    - Check multiple sources
    - Look for original reporting
    """)