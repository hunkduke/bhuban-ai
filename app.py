
import streamlit as st
import ollama

MODEL = "qwen2.5:7b"

st.set_page_config(
    page_title="Bhuban AI",
    page_icon="💬",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #0e0e0e;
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
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are Bhuban, a friendly, intelligent and helpful AI assistant. Explain things clearly and naturally."
        }
    ]

with st.sidebar:
    st.title("Bhuban")
    st.caption("Powered by Qwen 2.5")
    if st.button("＋ New Chat"):
        st.session_state.messages = [
            st.session_state.messages[0]
        ]
        st.rerun()

for message in st.session_state.messages:
    if message["role"] == "system":
        continue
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
                response = ollama.chat(
                    model=MODEL,
                    messages=st.session_state.messages
                )

                answer = response["message"]["content"]
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error("Couldn't connect to Bhuban. Make sure Ollama is running.")
                st.caption(str(error))
