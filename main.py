
import streamlit as st
import os
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

import streamlit.components.v1 as components

html = open("index.html", encoding="utf-8").read()
components.html(html, height=950, scrolling=True)
st.set_page_config(
    page_title="StoryVerse",
    page_icon="📖",
    layout="centered"
)

# Get Groq API key
try:
    groq_api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    groq_api_key = None

if not groq_api_key:
    groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("Groq API key not found. Please configure your API key.")
    st.stop()


# Create LangChain model and chain
@st.cache_resource
def create_chain(api_key):
    model = init_chat_model(
        "groq:openai/gpt-oss-20b",
        api_key=api_key
    )

    template = ChatPromptTemplate.from_template(
        """Create an engaging and creative story of approximately
        200 words in the {genre} genre.
        Give the story a suitable title and include a
        learning moral in one line."""
    )

    parser = StrOutputParser()

    story_chain = template | model | parser

    return story_chain


story_chain = create_chain(groq_api_key)


# Streamlit interface
st.title("📖 StoryVerse")
st.subheader("Your imagination, brought to life ✨")

st.write(
    "Choose your favourite genre and let AI create a unique story for you."
)

genres = [
    "Science Fiction",
    "Fantasy",
    "Mystery",
    "Horror",
    "Adventure",
    "Romance",
    "Motivational"
]

with st.form("story_form"):
    genre = st.selectbox(
        "Choose your story genre",
        genres
    )

    generate = st.form_submit_button(
        "✨ Generate Story"
    )

if generate:
    try:
        with st.spinner("Creating your story..."):
            result = story_chain.invoke({"genre": genre})

        st.success("Your story is ready!")

        st.markdown(result)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
