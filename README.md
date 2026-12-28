# 📖 StoryVerse – AI-Powered Story Generator

**Give it a prompt. Choose a genre. Let AI create the story.**

StoryVerse is a simple Generative AI application that turns user prompts into creative stories. Users can select a genre, provide an idea, and generate a story through an interactive chatbot interface.

I built this project to get hands-on experience with Large Language Models (LLMs), LangChain, and prompt engineering while exploring how generative AI can be used in everyday applications.

## ✨ What Can You Do With StoryVerse?

- Generate stories from your own prompts.
- Choose different story genres.
- Explore AI-generated creative content.
- Interact with an AI-powered chatbot.
- Experiment with prompts and see how they influence the generated stories.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Large Language Models (LLMs) | Story generation |
| LangChain | Working with LLMs and prompts |
| Prompt Engineering | Guiding the model's responses |
| Streamlit | Interactive web interface and deployment |

## ⚙️ How It Works

StoryVerse follows a simple generation workflow:

1. The user selects a story genre.
2. The user enters a prompt or story idea.
3. The application prepares the input for the language model.
4. LangChain helps manage the interaction with the LLM.
5. The model generates a story based on the provided instructions.
6. The generated story is displayed in the Streamlit interface.

## 🏗️ Application Workflow

```text
       User
        |
        v
   Select Genre
        |
        v
   Enter Prompt
        |
        v
   Prompt Processing
        |
        v
     LangChain
        |
        v
  Large Language Model
        |
        v
  Generated Story
        |
        v
  Streamlit Interface
```

## 🚀 Live Demo

Try StoryVerse here:

[**Open StoryVerse – Live Application**](https://lnkd.in/df8itTTa)

## 💻 Source Code

Explore the project on GitHub:

[**StoryVerse – GitHub Repository**](https://lnkd.in/d92k76Vr)

## 💻 Run Locally

Want to run StoryVerse on your own machine?

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd StoryVerse
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure your API key**

If your project uses an external LLM provider, add its API key using the environment variable expected by your application.

Avoid uploading API keys or other secrets to GitHub. Use a `.env` file locally and add it to `.gitignore`.

**6. Run the application**

```bash
streamlit run app.py
```

*Note: Replace `app.py` if your Streamlit entry-point file has a different name.*

## 📚 What I Learned

Building StoryVerse was my first practical step into Generative AI development.

During this project, I explored:

- How Large Language Models generate text.
- Connecting an LLM to a Python application.
- Using LangChain to work with language models.
- Writing prompts to guide AI-generated responses.
- Building an interactive chatbot interface with Streamlit.
- Turning an AI experiment into a usable web application.

## 🔮 Possible Improvements

- Add conversation memory for longer storytelling sessions.
- Allow users to continue or modify generated stories.
- Introduce more genre and writing-style options.
- Add options to control story length.
- Improve the user interface and story presentation.

## 👨‍💻 About Me

**Yash Geed**

B.Tech – Artificial Intelligence & Data Science

Interested in Machine Learning, Generative AI, and building practical AI applications.

- GitHub: [yashgeed-AI-DS](https://github.com/yashgeed-AI-DS)
- LinkedIn: [Yash Geed](https://www.linkedin.com/in/yash-geed-64a263408/)

---

*StoryVerse is one of my early projects in Generative AI, and it helped me move from learning LLM concepts to building an interactive application.*

⭐ If you like the project, consider giving the repository a star!
