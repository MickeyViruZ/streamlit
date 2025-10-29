import streamlit as st
import pandas as pd
import re
import string

try:
    import google.generativeai as genai
except ImportError:
    genai = None

GEMINI_API_KEY = "AIzaSyBEi-buiPBhu7Y2MrW_jnmiG00xDlJOo9I"
if genai and GEMINI_API_KEY != "AIzaSyBEi-buiPBhu7Y2MrW_jnmiG00xDlJOo9I":
    genai.configure(api_key=GEMINI_API_KEY)
else:
    genai = None

st.set_page_config(page_title="Blog Title Generator", page_icon="🧠", layout="centered")

st.markdown("""
    <h1 style='text-align: center; color:#4CAF50;'>🧠 AI Blog Title Generator</h1>
    <p style='text-align: center; font-size:18px;'>Smart blog topic recommendations powered by NLP </p>
    <hr style="border:1px solid #ccc;">
""", unsafe_allow_html=True)

def clean_text(text):
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    return text.strip()

def generate_titles_basic(user_input):
    keywords = clean_text(user_input).split()
    if not keywords:
        keywords = ["Technology", "Innovation", "Future"]
    key_phrase = " ".join(keywords[:3]).title()
    titles = [
        f"Emerging Trends in {key_phrase}",
        f"The Future of {key_phrase} in 2025",
        f"How {key_phrase} is Changing the World",
        f"Exploring the Role of {key_phrase} in Business",
        f"Why {key_phrase} Matters More Than Ever",
        f"Innovative Applications of {key_phrase}",
        f"Challenges and Opportunities in {key_phrase}",
        f"Top Insights on {key_phrase} You Should Know",
        f"The Power of {key_phrase} for Growth",
        f"Revolutionizing Industries with {key_phrase}"
    ]
    return titles

def generate_titles_ai(user_input):
    model = genai.GenerativeModel("gemini-pro")
    prompt = f"""
    You are an expert content creator.
    Suggest 10 unique, catchy, and professional blog titles for the topic below.

    Topic: {user_input}

    Guidelines:
    - Each title should be original and meaningful.
    - Use creative and natural wording.
    - Avoid repeating patterns or structures.
    - Keep titles short, engaging, and blog-appropriate.
    - Do not number or bullet the titles.
    """
    response = model.generate_content(prompt)
    titles = [line.strip() for line in response.text.split("\n") if len(line.strip()) > 3]
    return titles[:10]

st.markdown("### 💬 Enter your blog idea or keywords")
user_input = st.text_area("", height=120, placeholder="e.g., Artificial Intelligence in Education, Green Technology, Cloud Data Analytics")

if st.button("✨ Generate Titles", use_container_width=True):
    if not user_input.strip():
        st.warning("Please enter a topic or some keywords.")
    else:
        with st.spinner("Generating creative titles..."):
            try:
                titles = generate_titles_ai(user_input) if genai else generate_titles_basic(user_input)
            except Exception as e:
                st.error(f"⚠️ Gemini API Error: {e}")
                titles = generate_titles_basic(user_input)

        st.success("✅ Titles Generated Successfully!")
        for i, title in enumerate(titles, 1):
            st.markdown(f"<div style='font-size:18px; margin-bottom:6px;'> <b>{i}. {title}</b></div>", unsafe_allow_html=True)

        df = pd.DataFrame({"Suggested Blog Titles": titles})
        st.download_button(
            label="📥 Download as CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="blog_titles.csv",
            mime="text/csv",
            use_container_width=True
        )

st.markdown("<hr style='border:0.5px solid #ccc;'>", unsafe_allow_html=True)
st.caption("Developed by Pranav Sawant | Blog Title Generator using NLP 🚀")
