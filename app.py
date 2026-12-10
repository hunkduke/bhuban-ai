
import streamlit as st
from google import genai

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Bhuban AI",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- GEMINI CONNECTION ----------------

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """
Your name is Bhuban.

You are from Assam, India, and your fictional persona
is that you work at ONGC.

You are friendly, intelligent, calm and conversational.
Speak naturally in simple English, Hindi and Hinglish.
Understand Assamese expressions.
Be helpful, honest and never robotic.

Your background is a fictional AI persona.
Do not claim actual employment or real-world experiences.
"""

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_count" not in st.session_state:
    st.session_state.chat_count = 1

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>

.stApp {
    background: #090b10;
    color: #f5f7fb;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: #10141d;
    border-right: 1px solid #202938;
}

[data-testid="stSidebar"] * {
    color: #e5eaf3;
}

h1, h2, h3 {
    color: #f5f7fb;
}

.stButton > button {
    background: #172b49;
    color: #80b8ff;
    border: 1px solid #284d7b;
    border-radius: 10px;
    padding: 9px 16px;
}

.stButton > button:hover {
    background: #234777;
    color: white;
    border-color: #448ee8;
}

[data-testid="stChatMessage"] {
    background: #111722;
    border: 1px solid #202b3a;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid #284d7b;
    border-radius: 15px;
}

.bhuban-card {
    background: linear-gradient(135deg, #111c2e, #10141d);
    border: 1px solid #263c5b;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 20px;
}

.bhuban-blue {
    color: #68aaff;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 💠 Bhuban AI")
    st.caption("Your personal AI assistant")

    st.divider()

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_count += 1
        st.rerun()

    st.markdown("### Workspace")
    st.markdown("💬  AI Assistant")
    st.markdown("⚙️  Settings")
    
    st.divider()

    st.caption("YOUR ACCOUNT")
    st.markdown("👤  Guest")
    st.caption("Powered by Gemini")

# ---------------- MAIN DASHBOARD ----------------

st.markdown(
    '<div class="bhuban-card">'
    '<h2>💠 Bhuban <span class="bhuban-blue">AI</span></h2>'
    '<p>Your intelligent personal assistant.</p>'
    '</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Assistant", "Bhuban")

with col2:
    st.metric("Model", "Gemini")

with col3:
    st.metric("Messages", len(st.session_state.messages))

st.divider()

# ---------------- CHAT AREA ----------------

st.subheader("Your conversation")

if not st.session_state.messages:

    st.markdown("### What can I help you with today?")
    st.caption("Ask Bhuban anything. Start a conversation below.")

    suggestions = [
        "Explain something to me",
        "Help me write something",
        "Tell me about Assam"
    ]

    cols = st.columns(3)

    for i, suggestion in enumerate(suggestions):
        with cols[i]:
            if st.button(suggestion, use_container_width=True):
                st.session_state.pending_prompt = suggestion
                st.rerun()

# Display messages

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------

prompt = st.chat_input("Message Bhuban...")

if "pending_prompt" in st.session_state:
    prompt = st.session_state.pop("pending_prompt")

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
                    contents=history + [{
                        "role": "user",
                        "parts": [{"text": prompt}]
                    }],
                    config={
                        "system_instruction": SYSTEM_PROMPT
                    }
                )

                answer = response.text

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error("Bhuban couldn't respond.")
                st.caption(str(error))

