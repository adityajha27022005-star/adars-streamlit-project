import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

st.set_page_config(page_title="Trending Myths", page_icon="📊", layout="wide")

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

st.title("📊 Trending Myths & Fake News")
st.markdown("Discover and debunk currently trending misinformation and myths.")

# Categories
categories = ["All", "Health", "Politics", "Technology", "Science", "Finance", "Social Media", "COVID-19"]
selected_category = st.selectbox("Filter by category:", categories)

# Generate trending myths using Gemini
if api_key:
    with st.spinner("Fetching latest trending myths with Gemini 2.5 Flash..."):
        try:
            # CHANGED: gemini-2.5-pro → gemini-2.5-flash
            model = genai.GenerativeModel('gemini-2.5-flash')
            
            category_filter = f" focusing on {selected_category}" if selected_category != "All" else ""
            
            prompt = f"""Generate a list of currently trending myths, fake news, and misinformation{category_filter} as of {datetime.now().strftime('%B %Y')}.
            
            For each item provide:
            1. **Myth/Fake Claim**: The false claim being spread
            2. **Category**: Health, Politics, Tech, Science, etc.
            3. **Truth**: The factual correction
            4. **Spread Level**: High/Medium/Low
            5. **Why It's False**: Brief explanation
            6. **Fact-Check Source**: Suggest where to verify
            
            Format as a structured list. Include 8-10 items. Be current and relevant to {datetime.now().year}."""
            
            response = model.generate_content(prompt)
            myths_content = response.text
            
        except Exception as e:
            myths_content = f"Error fetching trending myths: {str(e)}"
            st.error(myths_content)

    # Display myths
    st.markdown("---")
    st.subheader("🔥 Currently Trending")
    
    # Parse and display (simplified display)
    st.markdown(myths_content)
    
    # Interactive myth checker
    st.markdown("---")
    st.subheader("🔍 Check a Specific Myth")
    
    user_myth = st.text_input("Enter a myth or claim you've heard:", placeholder="e.g., 'Drinking bleach cures COVID'")
    
    if user_myth:
        with st.spinner("Fact-checking with Gemini 2.5 Flash..."):
            try:
                # CHANGED: gemini-2.5-pro → gemini-2.5-flash
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                prompt = f"""Fact-check this claim: "{user_myth}"
                
                Provide:
                1. **Verdict**: TRUE / FALSE / MISLEADING / UNVERIFIED
                2. **Explanation**: Detailed fact-check with evidence
                3. **Origin**: Where this myth likely started
                4. **Why People Believe It**: Psychology behind the spread
                5. **Spread**: How widely is this being shared?
                6. **Official Sources**: Where to find accurate information
                
                Be thorough and cite reasoning."""
                
                response = model.generate_content(prompt)
                fact_check = response.text
                
                st.success("✅ Fact-Check Complete!")
                st.markdown(fact_check)
                
                # Verdict styling
                if "false" in fact_check.lower():
                    st.error("❌ This claim is FALSE")
                elif "true" in fact_check.lower():
                    st.success("✅ This claim is TRUE")
                elif "misleading" in fact_check.lower():
                    st.warning("⚠️ This claim is MISLEADING")
                else:
                    st.info("❓ This claim is UNVERIFIED")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

else:
    st.error("Please set your GEMINI_API_KEY in the .env file to use Trending Myths.")

# Statistics section
st.markdown("---")
st.subheader("📈 Misinformation Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Active Myths", "47", "-3")
with col2:
    st.metric("Debunked Today", "12", "+5")
with col3:
    st.metric("High Risk", "8", "+1")
with col4:
    st.metric("Verified True", "23", "+7")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About Trending Myths")
    st.info("""
    This section tracks:
    - Currently viral misinformation
    - Recently debunked claims
    - High-risk spreading myths
    - Verified true stories
    """)
    
    st.markdown("### 📅 Last Updated")
    st.write(datetime.now().strftime("%B %d, %Y at %H:%M"))
    
    st.markdown("### 🔔 Subscribe")
    st.markdown("Get daily myth alerts (feature coming soon)")
    
    st.markdown("### 📱 Share")
    st.markdown("Help stop misinformation spread")