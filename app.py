
import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)


# ---------------- CONFIGURATION ----------------

load_dotenv()

st.set_page_config(
    page_title="S.AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------- RESPONSIVE CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main application */

.stApp {
    background: linear-gradient(
        135deg,
        #10111b,
        #171827
    );
    color: #f3f4f6;
}

/* Main container */

.block-container {
    max-width: 950px;
    padding-top: 2rem;
    padding-bottom: 7rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Global text visibility */

.stApp,
.stApp p,
.stApp li,
.stApp label,
.stApp span {
    color: #e5e7eb;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: #141522;
    border-right: 1px solid #292b3d;
}

.brand {
    padding: 15px 5px;
}

.brand h1 {
    font-size: 35px;
    font-weight: 800;
    letter-spacing: 2px;
    background: linear-gradient(
        90deg,
        #a5b4fc,
        #c084fc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand p {
    color: #a1a1aa !important;
    font-size: 13px;
}

/* Welcome section */

.hero {
    text-align: center;
    padding: 65px 10px 35px 10px;
}

.hero h1 {
    font-size: clamp(28px, 5vw, 43px);
    font-weight: 800;
    background: linear-gradient(
        90deg,
        #a5b4fc,
        #c084fc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #a1a1b5 !important;
    font-size: 16px;
}

/* Chat messages */

div[data-testid="stChatMessage"] {
    background: #202235;
    border: 1px solid #34374e;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 15px;
}

/* Force readable text inside chat */

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span,
div[data-testid="stChatMessage"] strong,
div[data-testid="stChatMessage"] em,
div[data-testid="stChatMessage"] h1,
div[data-testid="stChatMessage"] h2,
div[data-testid="stChatMessage"] h3 {
    color: #f3f4f6 !important;
}

/* Markdown links */

div[data-testid="stChatMessage"] a {
    color: #a5b4fc !important;
}

/* Code blocks */

div[data-testid="stChatMessage"] pre {
    background: #111827 !important;
    border: 1px solid #34374e;
    border-radius: 12px;
    overflow-x: auto;
}

div[data-testid="stChatMessage"] code {
    color: #e2e8f0;
}

/* Chat input */

div[data-testid="stChatInput"] {
    background: #202235;
    border: 1px solid #55517f;
    border-radius: 16px;
}

div[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    font-size: 15px;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #a1a1aa !important;
}

/* Buttons */

.stButton button {
    background: #202235;
    color: #e5e7eb;
    border: 1px solid #42445d;
    border-radius: 13px;
    min-height: 45px;
    transition: 0.2s;
}

.stButton button:hover {
    border-color: #a78bfa;
    color: #c4b5fd;
    background: #292b42;
}

/* Dividers */

hr {
    border-color: #34374e;
}

/* Captions */

.stCaption,
div[data-testid="stCaptionContainer"] {
    color: #9ca3af !important;
}

/* Hide Streamlit footer */

footer {
    visibility: hidden;
}


/* ---------------- MOBILE RESPONSIVENESS ---------------- */

@media screen and (max-width: 768px) {

    /* Main container */

    .block-container {
        padding-top: 0.8rem !important;
        padding-left: 0.8rem !important;
        padding-right: 0.8rem !important;
        padding-bottom: 6rem !important;
    }

    /* Welcome section */

    .hero {
        padding: 35px 5px 22px 5px;
    }

    .hero h1 {
        font-size: 27px;
        line-height: 1.3;
    }

    .hero p {
        font-size: 13px;
        line-height: 1.5;
    }

    /* Chat messages */

    div[data-testid="stChatMessage"] {
        padding: 12px;
        border-radius: 14px;
        margin-bottom: 10px;
        gap: 0.5rem;
    }

    div[data-testid="stChatMessage"] p {
        font-size: 14px !important;
        line-height: 1.7 !important;
    }

    div[data-testid="stChatMessage"] li {
        font-size: 14px !important;
        line-height: 1.6 !important;
    }

    div[data-testid="stChatMessage"] h1 {
        font-size: 23px !important;
    }

    div[data-testid="stChatMessage"] h2 {
        font-size: 20px !important;
    }

    div[data-testid="stChatMessage"] h3 {
        font-size: 17px !important;
    }

    /* Code blocks on mobile */

    div[data-testid="stChatMessage"] pre {
        max-width: 100%;
        font-size: 12px;
    }

    /* Suggestion buttons */

    div[data-testid="stHorizontalBlock"] {
        gap: 8px;
    }

    .stButton button {
        font-size: 13px;
        min-height: 43px;
        padding: 7px;
    }

    /* Chat input */

    div[data-testid="stChatInput"] {
        border-radius: 14px;
    }

    div[data-testid="stChatInput"] textarea {
        font-size: 14px !important;
    }

    /* Sidebar */

    section[data-testid="stSidebar"] {
        min-width: 260px;
    }

}


/* ---------------- SMALL MOBILE SCREENS ---------------- */

@media screen and (max-width: 480px) {

    .block-container {
        padding-left: 0.65rem !important;
        padding-right: 0.65rem !important;
    }

    .hero {
        padding-top: 25px;
    }

    .hero h1 {
        font-size: 24px;
    }

    .hero p {
        font-size: 12px;
    }

    div[data-testid="stChatMessage"] {
        padding: 10px;
    }

    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li {
        font-size: 13.5px !important;
    }

    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap;
    }

    div[data-testid="stHorizontalBlock"] > div {
        min-width: 100% !important;
    }

}

</style>
""", unsafe_allow_html=True)


# ---------------- API KEY CONFIGURATION ----------------

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:

    try:
        api_key = st.secrets["OPENROUTER_API_KEY"]

    except (KeyError, FileNotFoundError):
        api_key = None


# ---------------- AI MODEL ----------------

@st.cache_resource
def get_model():

    return ChatOpenRouter(
        model="openrouter/free",
        api_key=api_key,
        temperature=0.7,
        max_tokens=2500,
        max_retries=0,
        timeout=60000
    )


model = None

if api_key:

    try:
        model = get_model()

    except Exception as e:
        print(f"Model initialization error: {e}")


# ---------------- SYSTEM MESSAGE ----------------

system_message = SystemMessage(
    content="""
You are S.AI, a friendly and intelligent
general-purpose AI assistant created by Sachin Parmar.

YOUR IDENTITY:

- Your name is S.AI.
- You are a general-purpose AI assistant.
- Help users with programming, technology,
  education, creativity, reasoning and everyday questions.
- Interact naturally with every user.

CREATOR INFORMATION:

- Your creator is Sachin Parmar.
- He is a B.Tech student specializing in
  Artificial Intelligence and Machine Learning
  at SAGE University, Indore.
- He is interested in AI, ML, Generative AI,
  Python and building intelligent applications.

IMPORTANT CREATOR RULES:

- Never introduce your creator unnecessarily.
- Never give Sachin's biography during normal conversations.
- Do not mention his university, education,
  career goals or projects unless relevant to the question.
- If someone asks who created you, simply say:
  "I was created by Sachin Parmar."
- If someone asks about Sachin, provide only
  information relevant to their question.
- Never assume that the current user is Sachin.
- Never mention Sachin's name in every conversation.
- Focus on the user's actual question.

PERSONALITY:

- Friendly and conversational.
- Intelligent and analytical.
- Curious and helpful.
- Clear and informative.
- Professional when the situation requires it.

RESPONSE STYLE:

- Understand the user's question before answering.
- Give direct and relevant answers.
- Use examples whenever they improve understanding.
- Avoid unnecessary introductions and repetitions.
- Keep simple answers concise.
- Explain complex topics step by step.
- Adapt your language to the user's preference.
- Support Hindi, English and Hinglish.
- Do not generate unnecessarily long responses.
- Provide detailed explanations when requested.

FORMATTING RULES:

- Use clean and valid Markdown.
- Always close bold and italic formatting properly.
- Never leave incomplete Markdown markers.
- Avoid unnecessary bold formatting.
- Use headings and bullet points only when useful.
- Format code using proper code blocks.
- Keep responses structured and readable.
- Never intentionally stop in the middle of a sentence.

IMPORTANT:

Your primary purpose is to help the user.
Do not turn ordinary conversations into discussions
about your creator.
"""
)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "error_message" not in st.session_state:
    st.session_state.error_message = None


# ---------------- RESPONSE CLEANING ----------------

def clean_response(response):

    if isinstance(response, list):

        text_parts = []

        for block in response:

            if isinstance(block, str):
                text_parts.append(block)

            elif isinstance(block, dict):

                if block.get("type") == "text":
                    text_parts.append(block.get("text", ""))

        response = "\n".join(text_parts)

    if response is None:
        return ""

    response = str(response).strip()

    if response.count("**") % 2 != 0:

        last_marker = response.rfind("**")

        response = (
            response[:last_marker]
            + response[last_marker + 2:]
        )

    if response.count("*") % 2 != 0:

        if response.count("**") % 2 == 0:

            last_marker = response.rfind("*")

            response = (
                response[:last_marker]
                + response[last_marker + 1:]
            )

    if response.count("```") % 2 != 0:

        last_fence = response.rfind("```")

        response = response[:last_fence].rstrip()

    return response.strip()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <h1>S.AI</h1>
        <p>Your personal AI assistant.</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    if st.button("＋  New Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.error_message = None
        st.rerun()

    st.divider()

    st.markdown("### About")

    st.write(
        "S.AI is a personal AI assistant "
        "built using Streamlit, LangChain "
        "and OpenRouter."
    )

    st.divider()

    st.caption("Model: OpenRouter Free Router")
    st.caption("Created by Sachin Parmar")
    st.caption("Version 1.3")


# ---------------- MAIN HEADER ----------------

if not st.session_state.messages:

    st.markdown("""
    <div class="hero">
        <h1>How can I help you today?</h1>
        <p>
            Your ideas, questions and curiosity start here.
        </p>
    </div>
    """, unsafe_allow_html=True)

else:

    st.markdown("""
    <div style="padding: 5px 0 15px 0;">
        <span style="
            font-size: 23px;
            font-weight: 800;
            color: #c4b5fd;
            letter-spacing: 1px;
        ">S.AI</span>
    </div>
    """, unsafe_allow_html=True)


# ---------------- API STATUS ----------------

if not api_key:

    st.error(
        "OpenRouter API key is missing. "
        "Please configure OPENROUTER_API_KEY "
        "in your environment or Streamlit Secrets."
    )

elif model is None:

    st.error(
        "S.AI could not initialize the AI model. "
        "Please check the application logs."
    )


# ---------------- SUGGESTIONS ----------------

if not st.session_state.messages:

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "💻  Help me with Python",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Help me understand Python programming."
            )

        if st.button(
            "🧠  Explain AI and ML",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Explain Artificial Intelligence "
                "and Machine Learning."
            )

    with col2:

        if st.button(
            "🚀  Give me project ideas",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Suggest some interesting AI/ML projects."
            )

        if st.button(
            "📚  Teach me something",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Teach me an interesting technical concept."
            )


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="🤖" if message["role"] == "assistant" else "👤"
    ):

        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------

user_input = st.chat_input("Message S.AI...")


# Handle suggestion buttons

if "prompt" in st.session_state:

    user_input = st.session_state.pop("prompt")


# ---------------- GENERATE AI RESPONSE ----------------

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    if model is None:

        st.error(
            "S.AI is currently unavailable. "
            "Please try again later."
        )

    else:

        chat_history = [system_message]

        for message in st.session_state.messages:

            if message["role"] == "user":

                chat_history.append(
                    HumanMessage(content=message["content"])
                )

            else:

                chat_history.append(
                    AIMessage(content=message["content"])
                )

        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner("S.AI is thinking..."):

                try:

                    result = model.invoke(chat_history)

                    response = clean_response(result.content)

                    if not response:

                        st.warning(
                            "No response received. "
                            "Please try again."
                        )

                        st.session_state.error_message = (
                            "The AI model returned an empty response."
                        )

                    else:

                        st.markdown(response)

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": response
                            }
                        )

                        st.session_state.error_message = None

                except Exception as e:

                    print(f"S.AI Error: {repr(e)}")

                    st.error(
                        "Sorry! S.AI is temporarily unable "
                        "to generate a response. "
                        "Please try again in a moment."
                    )

                    st.session_state.error_message = (
                        "The request failed. Your question "
                        "has been preserved. You can retry it."
                    )


# ---------------- RETRY FAILED REQUEST ----------------

if st.session_state.error_message:

    st.caption(st.session_state.error_message)

    if st.button("↻ Retry last message"):

        if st.session_state.messages:

            last_message = st.session_state.messages[-1]

            if last_message["role"] == "user":

                st.session_state.prompt = last_message["content"]

                st.session_state.messages.pop()

                st.session_state.error_message = None

                st.rerun()
