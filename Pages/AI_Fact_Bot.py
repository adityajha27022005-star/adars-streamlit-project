import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Fact Bot", page_icon="🤖", layout="wide")

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

st.title("🤖 AI Fact Bot")
st.markdown("Ask me anything! I'll verify facts and detect misinformation.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages using Streamlit native chat components
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if api_key:
    user_input = st.chat_input("Ask a question or paste news to verify...")
    
    if user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Generate response with Gemini
        with st.spinner("Analyzing with Gemini 2.5 Flash..."):
            try:
                # CHANGED: gemini-2.5-pro → gemini-2.5-flash
                model = genai.GenerativeModel('gemini-2.5-flash')
                
                prompt = f"""You are an expert fact-checking AI assistant. Analyze the following query for misinformation, fake news, or factual accuracy. 
                Provide a detailed response with:
                1. Verdict (True/False/Misleading/Unverified)
                2. Explanation with evidence
                3. Confidence level (percentage)
                4. Sources or reasoning
                
                Query: {user_input}
                
                Respond in a clear, structured format."""
                
                response = model.generate_content(prompt)
                bot_response = response.text
                
            except Exception as e:
                bot_response = f"❌ Error: {str(e)}. Please check your API key and try again."
        
        # Add bot response
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        
        # Display bot response
        with st.chat_message("assistant"):
            st.markdown(bot_response)
        
        # Rerun to update UI
        st.rerun()
else:
    st.error("Please set your GEMINI_API_KEY in the .env file to use the AI Fact Bot.")

# Clear chat button
if st.session_state.messages:
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Sidebar info
with st.sidebar:
    st.header("ℹ️ About AI Fact Bot")
    st.info("""
    This bot uses Google Gemini 2.5 Flash to:
    - Verify factual claims
    - Detect misinformation
    - Provide evidence-based answers
    - Explain reasoning process
    """)
    
    st.markdown("### 💡 Tips")
    st.markdown("""
    - Be specific in your questions
    - Include sources if available
    - Ask about current events
    - Request evidence for claims
    """)