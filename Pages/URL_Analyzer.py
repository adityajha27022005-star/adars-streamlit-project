import streamlit as st
import google.generativeai as genai
import requests
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv
from urllib.parse import urlparse

load_dotenv()

st.set_page_config(page_title="URL Analyzer", page_icon="🔗", layout="wide")

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

st.title("🔗 URL & Website Analyzer")
st.markdown("Enter a URL to analyze the website credibility and content authenticity.")

# URL input
url_input = st.text_input("Enter URL to analyze:", placeholder="https://example.com/news/article")

if url_input and api_key:
    # Validate URL
    parsed = urlparse(url_input)
    if not parsed.scheme:
        url_input = "https://" + url_input
    
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("🌐 Website Information")
        
        try:
            # Fetch website content
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url_input, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic info
            title = soup.find('title')
            title_text = title.get_text() if title else "No title found"
            
            # Meta description
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            description = meta_desc['content'] if meta_desc else "No description found"
            
            # Domain info
            domain = parsed.netloc or urlparse(url_input).netloc
            
            st.markdown(f"**📌 Title:** {title_text}")
            st.markdown(f"**🔗 Domain:** {domain}")
            st.markdown(f"**📄 Status:** {response.status_code}")
            st.markdown(f"**📝 Description:** {description[:200]}...")
            
            # Extract article text
            paragraphs = soup.find_all('p')
            article_text = ' '.join([p.get_text() for p in paragraphs[:10]])
            
            with st.expander("View extracted content"):
                st.write(article_text[:1000] + "...")
            
            # Domain credibility indicators
            st.markdown("### 🛡️ Domain Analysis")
            
            trusted_domains = ['bbc.com', 'reuters.com', 'apnews.com', 'npr.org', 'cnn.com', 
                             'nytimes.com', 'washingtonpost.com', 'theguardian.com', 'aljazeera.com',
                             'who.int', 'cdc.gov', 'gov', 'edu']
            
            suspicious_domains = ['click', 'news', 'viral', 'buzz', 'trend', 'world', 'daily', 'truth']
            
            domain_lower = domain.lower()
            
            is_trusted = any(trusted in domain_lower for trusted in trusted_domains)
            is_suspicious = any(susp in domain_lower for susp in suspicious_domains)
            
            if is_trusted:
                st.success("✅ Domain appears to be from a reputable source")
            elif is_suspicious:
                st.warning("⚠️ Domain contains common clickbait patterns")
            else:
                st.info("ℹ️ Domain reputation unknown - verify independently")
            
        except Exception as e:
            st.error(f"Error fetching URL: {str(e)}")
            article_text = ""
    
    with col2:
        st.subheader("🔍 AI Content Analysis")
        
        if article_text:
            with st.spinner("Analyzing content with Gemini 2.5 Flash..."):
                try:
                    # CHANGED: gemini-2.5-pro → gemini-2.5-flash
                    model = genai.GenerativeModel('gemini-2.5-flash')
                    
                    prompt = f"""Analyze this web content for credibility and misinformation:
                    
                    URL: {url_input}
                    Title: {title_text}
                    Content: {article_text[:2000]}
                    
                    Provide analysis:
                    1. **Website Credibility**: Rate 0-100%
                    2. **Content Verdict**: Reliable / Suspicious / Fake / Biased
                    3. **Red Flags**:
                       - Sensationalist language
                       - Lack of sources
                       - Anonymous authors
                       - Clickbait patterns
                    4. **Source Quality**: Check for citations and references
                    5. **Bias Assessment**: Political leaning, if any
                    6. **Comparison**: How does this compare to mainstream reporting?
                    7. **Final Recommendation**: Should users trust this source?
                    
                    Be specific and thorough."""
                    
                    response = model.generate_content(prompt)
                    analysis = response.text
                    
                    st.success("✅ Analysis Complete!")
                    st.markdown(analysis)
                    
                    # Trust score visualization
                    if "credibility" in analysis.lower():
                        try:
                            import re
                            score_match = re.search(r'(\d{1,3})%', analysis)
                            if score_match:
                                score = int(score_match.group(1))
                                st.progress(score / 100, text=f"Trust Score: {score}%")
                        except:
                            pass
                    
                except Exception as e:
                    st.error(f"AI Analysis error: {str(e)}")
        else:
            st.warning("Could not extract content for analysis")
    
    # Safety tips
    st.markdown("---")
    st.subheader("🛡️ Website Safety Check")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**HTTPS Check**\nAlways ensure the site uses HTTPS encryption")
    
    with col2:
        st.info("**About Page**\nCheck if the site has a legitimate about page")
    
    with col3:
        st.info("**Contact Info**\nLook for valid contact information")

elif not api_key:
    st.error("Please set your GEMINI_API_KEY in the .env file to use the URL Analyzer.")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About URL Analysis")
    st.info("""
    We analyze URLs for:
    - Domain reputation
    - Content credibility
    - Source verification
    - Bias detection
    - Security indicators
    """)
    
    st.markdown("### 🚩 Red Flags")
    st.markdown("""
    - No HTTPS
    - Recently created domain
    - No author information
    - Excessive ads
    - Spelling errors
    - Sensational headlines
    """)
    
    st.markdown("### ✅ Green Flags")
    st.markdown("""
    - Established domain
    - Author credentials
    - Cited sources
    - Professional design
    - Contact information
    - About page present
    """)