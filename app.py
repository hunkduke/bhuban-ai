
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Bhuban AI",
    page_icon="💬",
    layout="centered"
)

# Connect to Gemini securely
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """
You are Bhuban, a personal AI assistant.
You are friendly, intelligent, helpful and conversational.
Explain complicated things simply.
Be honest when you don't know something.
"""

st.markdown("""
<style>
.stApp {
    background-color: #0e0e0e;
    color: white;
}
header {
    background: transparent !important;
}
.block-container {
    max-width: 850px;
    padding-top: 3rem;
}
[data-testid="stChatMessage"] {
    border-radius: 14px;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("Bhuban")
st.caption("Your personal AI assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("Bhuban")
    st.caption("Powered by Gemini")

    if st.button("＋ New Chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Message Bhuban...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Bhuban is thinking..."):
            try:
                history = [
                    {
                        "role": "user" if m["role"] == "user" else "model",
                        "parts": [{"text": m["content"]}]
                    }
                    for m in st.session_state.messages[:-1]
                ]

                response = client.models.generate_content(
                    model=MODEL,
                    contents=history + [
                        {
                            "role": "user",
                            "parts": [{"text": SYSTEM_PROMPT + "\n\n" + prompt}]
                        }
                    ]
                )

                answer = response.text
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error("Bhuban couldn't connect to Gemini.")
                st.caption(str(error))
