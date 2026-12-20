# 🤖 S.AI — Your Personal AI Chatbot

<p align="center">
  <strong>An intelligent conversational AI assistant built with Python, Streamlit, LangChain, and OpenRouter.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-Integration-1C3C3C?logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-Powered-purple" />
  <img src="https://img.shields.io/badge/Status-Deployed-success" />
</p>

---

## 💡 About The Project

**S.AI** is a personal AI-powered chatbot designed to provide an interactive and intelligent conversational experience.

Built using Python and Streamlit, the application integrates LangChain with the OpenRouter API to generate AI-powered responses and maintain conversational context.

The goal of this project is to explore Generative AI, understand LLM integration, and develop practical experience in building and deploying AI-powered applications.

S.AI is an evolving project that will continue to grow with new AI capabilities and improvements.

## ✨ Key Features

- **AI-Powered Conversations:** Interact with an AI model through natural language.
- **Conversation Memory:** Maintains chat context for more meaningful conversations.
- **Interactive UI:** Clean, dark-themed interface inspired by modern AI chat applications.
- **New Chat:** Start a fresh conversation whenever needed.
- **Suggested Prompts:** Get started with predefined conversation suggestions.
- **Markdown Support:** Displays formatted AI responses.
- **Loading Indicators:** Provides feedback while generating responses.
- **Error Handling:** Handles API-related errors gracefully.
- **Cloud Deployment:** Accessible through Streamlit Community Cloud.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and UI |
| LangChain | LLM integration and conversation handling |
| OpenRouter API | Access to AI language models |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and source code management |

## ⚙️ How It Works

S.AI follows a simple AI-powered conversational workflow:

```text
        User Input
             |
             ▼
      Streamlit Interface
             |
             ▼
       LangChain Layer
             |
             ▼
       OpenRouter API
             |
             ▼
       AI Language Model
             |
             ▼
       Generated Response
             |
             ▼
      Display in Chat UI
```

The user enters a message through the Streamlit interface. LangChain handles the conversation interaction and communicates with the selected language model through OpenRouter. The generated response is then displayed in the chat interface.

## 📂 Project Structure

```text
s-ai-chatbot/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Project dependencies
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## 🚀 Getting Started

Follow these steps to run S.AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/sachinparmar80409-art/s-ai-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd s-ai-chatbot
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own OpenRouter API key.

**Important:** Never upload API keys or other sensitive credentials to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Security

- API credentials are managed through environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- Deployment secrets are configured separately through Streamlit Community Cloud.

## 🔮 Future Improvements

S.AI is an ongoing learning project. Potential enhancements include:

- Integration of additional LLM models.
- Retrieval-Augmented Generation (RAG).
- PDF and document-based conversations.
- Persistent chat history.
- Improved conversational memory.
- More advanced AI agent capabilities.
- Voice-based interaction.

## 🎯 Learning Objectives

Through this project, I am exploring:

- Generative AI and Large Language Models (LLMs).
- LangChain architecture and integrations.
- API-based model interaction.
- Prompt engineering and conversational context.
- Python application development.
- Environment management and API security.
- Application deployment using Streamlit Community Cloud.

## 👨‍💻 Author

**Sachin Parmar**

B.Tech Student | Artificial Intelligence & Machine Learning

- GitHub: [@sachinparmar80409-art](https://github.com/sachinparmar80409-art)
- Project Repository: [S.AI Chatbot](https://github.com/sachinparmar80409-art/s-ai-chatbot)

---

<p align="center">
  <strong>Building. Learning. Experimenting. Evolving. 🚀</strong>
</p>

<p align="center">
  If you find this project interesting, consider giving it a ⭐!
</p>
