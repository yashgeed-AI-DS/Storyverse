import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain,RunnableParallel,RunnablePassthrough
from langchain_classic.schema import StrOutputParser
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


template = ChatPromptTemplate.from_template("Create engaging and creative story with title of your preferred {genre} of 100 words and learning moral in one line")
groq_api_key = st.secrets.get(
    "GROQ_API_KEY",
    os.getenv("GROQ_API_KEY")
)

model = init_chat_model("groq:openai/gpt-oss-20b",api_key=groq_api_key)
parser = StrOutputParser()
chain = template|model|parser
res = chain.invoke({"genre": "Science Fiction"})
print(res)
class StoryRequest(BaseModel):
    genre: str


@app.get("/")
def home():
    return {"message": "StoryVerse API is running!"}


@app.post("/generate")
def generate_story(request: StoryRequest):
    result = chain.invoke({"genre": request.genre})
    return {"story": result}
