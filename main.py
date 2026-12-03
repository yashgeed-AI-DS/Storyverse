
import streamlit as st
import os
import html
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Page configuration must come first
st.set_page_config(
    page_title="StoryVerse",
    page_icon="📖",
    layout="centered"
)

load_dotenv()

# Custom styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,0,400&family=Manrope:wght@400;600;800&display=swap');

.stApp {
    background:
    radial-gradient(1200px 700px at 80% -10%, #2a1f7a 0%, transparent 60%),
    radial-gradient(900px 600px at 0% 100%, #4a1650 0%, transparent 55%),
    #0b0d2a;
    color: #eef0ff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 760px;
    padding-top: 3rem;
}

h1, h2, h3, p, label {
    font-family: 'Manrope', sans-serif;
}

.hero {
    text-align: center;
    padding: 20px 0 30px;
}

.logo {
    color: #9aa0cf;
    font-family: 'Fraunces', serif;
    font-size: 22px;
    font-weight: 700;
}

.hero h1 {
    font-family: 'Fraunces', serif;
    font-size: 55px;
    line-height: 1.1;
    color: #eef0ff;
}

.gradient-text {
    background: linear-gradient(90deg,#8b6bff,#ff7ab8,#62f0d2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #9aa0cf;
    font-size: 16px;
}

div[data-testid="stRadio"] label {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 25px;
    padding: 7px 14px;
}

div[data-testid="stRadio"] label p {
    color: #eef0ff;
}

div[data-testid="stTextInput"] input {
    background: rgba(0,0,0,0.28);
    color: white;
    border-radius: 12px;
}

div.stButton > button {
    border-radius: 12px;
    font-weight: 700;
    background: linear-gradient(135deg,#62f0d2,#b5ffe9);
    color: #120a3a;
    border: none;
}

.story-card {
    margin-top: 25px;
    padding: 30px;
    border-radius: 22px;
    background: linear-gradient(160deg,
        rgba(255,255,255,.10),
        rgba(255,255,255,.03));
    border: 1px solid rgba(255,255,255,.12);
    border-left: 6px solid #8b6bff;
    box-shadow: 0 25px 70px rgba(0,0,0,.35);
}

.genre-tag {
    color: #62f0d2;
    border: 1px solid rgba(98,240,210,.4);
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 13px;
}

.story-title {
    font-family: 'Fraunces', serif;
    font-size: 32px;
    color: #eef0ff;
    margin-top: 22px;
}

.story-body {
    font-family: 'Fraunces', serif;
    font-size: 19px;
    line-height: 1.8;
    color: #e4e6ff;
    white-space: pre-wrap;
}

.moral {
    margin-top: 20px;
    padding: 16px;
    border-radius: 12px;
    background: rgba(255,122,184,.10);
    border: 1px solid rgba(255,122,184,.3);
    color: #eef0ff;
}

.moral strong {
    color: #ff7ab8;
}

.footer {
    text-align: center;
    color: #9aa0cf;
    padding: 30px;
}
</style>
""", unsafe_allow_html=True)


# API key
try:
    groq_api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("Groq API key not found. Configure your API key.")
    st.stop()


# LangChain model
@st.cache_resource
def create_chain(api_key):

    model = init_chat_model(
        "groq:openai/gpt-oss-20b",
        api_key=api_key
    )

    template = ChatPromptTemplate.from_template("""
    Create an engaging and creative story of approximately
    100 words in the {genre} genre.

    Give the story a suitable title.
    Include the story and a one-line learning moral.

    Format:
    Title: [Story Title]

    [Story]

    Moral: [One-line moral]
    """)

    parser = StrOutputParser()

    return template | model | parser


story_chain = create_chain(groq_api_key)


# Hero section
st.markdown("""
<div class="hero">
    <div class="logo">✦ StoryVerse</div>
    <h1>Pick a genre.<br>
    <span class="gradient-text">Get a whole story.</span></h1>
    <p class="subtitle">
    A fresh 100-word tale with a title and a one-line moral,
    written by AI in seconds.
    </p>
</div>
""", unsafe_allow_html=True)


# Genre selection
genres = [
    "Science Fiction",
    "Fantasy",
    "Mystery",
    "Horror",
    "Romance",
    "Adventure",
    "Comedy",
    "Fairy Tale"
]

if "story" not in st.session_state:
    st.session_state.story = ""

if "story_genre" not in st.session_state:
    st.session_state.story_genre = ""

st.markdown("### ✨ Choose your story genre")

genre = st.radio(
    "Select a genre",
    genres,
    horizontal=True,
    label_visibility="collapsed"
)

custom_genre = st.text_input(
    "Custom genre",
    placeholder="Or type your own genre, e.g. Cyberpunk noir"
)

if st.button("✨ Write my story", use_container_width=True):

    selected_genre = custom_genre.strip() or genre

    try:
        with st.spinner(f"Weaving a {selected_genre} story..."):

            result = story_chain.invoke({
                "genre": selected_genre
            })

            st.session_state.story = result
            st.session_state.story_genre = selected_genre

    except Exception as e:
        st.error(f"Story generation failed: {e}")


# Display generated story
if st.session_state.story:

    raw_story = st.session_state.story

    lines = raw_story.splitlines()

    title = "Untitled"
    moral = ""
    body_lines = []

    for line in lines:
        cleaned = line.strip()

        if cleaned.lower().startswith("title:"):
            title = cleaned.split(":", 1)[1].strip()

        elif cleaned.lower().startswith("moral:"):
            moral = cleaned.split(":", 1)[1].strip()

        elif cleaned:
            body_lines.append(cleaned)

    body = "\n\n".join(body_lines)

    st.markdown(f"""
    <div class="story-card">
        <span class="genre-tag">
            {html.escape(st.session_state.story_genre)}
        </span>
        <div class="story-title">
            {html.escape(title)}
        </div>
        <div class="story-body">
            {html.escape(body)}
        </div>
        <div class="moral">
            <strong>Moral ✨</strong><br>
            {html.escape(moral)}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.download_button(
        "📋 Download your story",
        data=raw_story,
        file_name="storyverse.txt",
        mime="text/plain",
        use_container_width=True
    )

    if st.button("🔄 Write another story", use_container_width=True):
        st.session_state.story = ""
        st.rerun()


st.markdown("""
<div class="footer">
    Built with Streamlit, LangChain and Groq ✨
</div>
""", unsafe_allow_html=True)
