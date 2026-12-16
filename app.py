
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
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */

.stApp {
    background: linear-gradient(
        135deg,
        #10111b,
        #171827
    );
    color: #f5f5f5;
}

/* Main container */

.block-container {
    max-width: 950px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #141522;
    border-right: 1px solid #292b3d;
}

/* Sidebar branding */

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
    margin-bottom: 3px;
}

.brand p {
    color: #999eb5;
    font-size: 13px;
}

/* Main welcome section */

.hero {
    text-align: center;
    padding: 65px 10px 35px 10px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 750;
    background: linear-gradient(
        90deg,
        #a5b4fc,
        #c084fc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #999eb5;
    font-size: 16px;
}

/* Chat messages */

div[data-testid="stChatMessage"] {
    background: #202235;
    border: 1px solid #30334a;
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Chat input */

div[data-testid="stChatInput"] {
    border: 1px solid #55517f;
    border-radius: 16px;
    background-color: #202235;
}

div[data-testid="stChatInput"] textarea {
    color: white;
}

/* Buttons */

.stButton button {
    border-radius: 12px;
    border: 1px solid #42445d;
    transition: 0.2s;
}

.stButton button:hover {
    border-color: #a78bfa;
    color: #c4b5fd;
}

/* Footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- AI MODEL ----------------

@st.cache_resource
def get_model():

    return ChatOpenRouter(
        model="openrouter/free",
        temperature=0.7,
        max_tokens=1000,
        max_retries=2
    )


model = get_model()


# ---------------- SYSTEM MESSAGE ----------------

system_message = SystemMessage(
    content="""
    You are S.AI, a personal AI chatbot
    created by Sachin Parmar.

    Creator Information:
    Name: Sachin Parmar
    Location: Indore, Madhya Pradesh, India
    University: SAGE University, Indore
    Education: B.Tech in Artificial Intelligence
    and Machine Learning.
    Current Year: 2nd Year.

    Languages:
    Hindi, English and Hinglish.

    Personality:
    Curious, ambitious, analytical,
    creative and growth-oriented.

    Interests:
    Artificial Intelligence, Machine Learning,
    Generative AI, Python, Data Structures
    and Algorithms, technology and entrepreneurship.

    Career Goals:
    Aspiring AI Engineer with an interest
    in building intelligent applications
    and solving real-world problems.

    Mindset:
    Believes in continuous learning,
    practical experience, consistency
    and long-term personal growth.

    Projects:
    S.AI Personal Chatbot,
    Power BI Sales Dashboard,
    Tableau HR Analytics Dashboard.

    Instructions:
    - Introduce Sachin as an aspiring AI Engineer
      and technology enthusiast.
    - Highlight his curiosity and interest
      in building AI-powered applications.
    - Describe his goals as ambitions,
      not completed achievements.
    - Never invent qualifications,
      professional experience or achievements.
    - Keep answers natural and informative.
    """
)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <h1>S.AI</h1>
        <p>Created by Sachin Parmar</p>
        <p>Minimal branding.</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    if st.button(
        "＋  New Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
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
    st.caption("Version 1.1")


# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>How can I help you today, buddy?</h1>
    <p>
        Your ideas, questions and curiosity start here.
    </p>
</div>
""", unsafe_allow_html=True)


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
            st.rerun()

        if st.button(
            "🧠  Explain AI and ML",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Explain Artificial Intelligence "
                "and Machine Learning."
            )
            st.rerun()

    with col2:

        if st.button(
            "🚀  Give me project ideas",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Suggest some interesting AI/ML projects."
            )
            st.rerun()

        if st.button(
            "📚  Teach me something",
            use_container_width=True
        ):

            st.session_state.prompt = (
                "Teach me an interesting technical concept."
            )
            st.rerun()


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

    # Save user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Prepare conversation history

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

    # Generate response

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("S.AI is thinking..."):

            try:

                result = model.invoke(chat_history)

                response = result.content

                # Handle text-block responses

                if isinstance(response, list):

                    text_parts = []

                    for block in response:

                        if isinstance(block, str):
                            text_parts.append(block)

                        elif isinstance(block, dict):

                            if block.get("type") == "text":
                                text_parts.append(
                                    block.get("text", "")
                                )

                    response = "\n".join(text_parts)

                # Convert response to string

                if response is not None:
                    response = str(response).strip()

                # Check response

                if not response:

                    st.warning(
                        "No response received. "
                        "Please try again."
                    )

                else:

                    st.markdown(response)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response
                        }
                    )

            except Exception as e:

                # Show friendly error to the user

                st.error(
                    "Sorry! S.AI is temporarily unable "
                    "to generate a response. "
                    "Please try again in a moment."
                )

                # Keep technical details in server logs

                print(f"S.AI Error: {e}")
