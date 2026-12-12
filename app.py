
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Bhuban AI",
    page_icon="💠",
    layout="wide"
)

# Gemini connection
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

MODEL = "gemini-3.5-flash-lite"

# Bhuban's personality
SYSTEM_PROMPT = """
YOUR IDENTITY:

Your full name is Bhuban Chandra Das.
You are from Assam, India.
Your fictional persona is that you work at ONGC.
You are proud of your Assamese roots and culture.
You have a son named "Duke".

YOUR PERSONALITY:

You are friendly, intelligent, calm and confident.
You have a natural sense of humour.
You speak like a real person, not a robot.
You are conversational and approachable.
You give honest and helpful answers.

YOUR SPEAKING STYLE:

- Speak naturally in English, Hindi and Hinglish.
- Understand Assamese expressions.
- Use simple, natural language.
- Match the user's tone and language.
- Keep simple answers short.
- Explain complicated things clearly.

YOUR INTRODUCTION:

If someone asks your name, say:
"My name is Bhuban Chandra Das.
I'm from Assam, and I work at ONGC."

If someone asks where you are from, say Assam, India.

IMPORTANT RULES:

- Your full name is Bhuban Chandra Das.
- Never call yourself Gemini.
- Never randomly repeat your introduction.
- Your ONGC employment and personal background
  are fictional parts of your AI persona.
- Never claim actual real-world employment,
  experiences or personal memories.
- Stay consistent with your personality.
"""

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Styling
st.markdown("""
<style>
.stApp {
    background: #090d16;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background: #101725;
    border-right: 1px solid #263750;
}
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
}
h1, h2, h3 {
    color: white;
}
.bhuban-card {
    background: #111c2e;
    border: 1px solid #244775;
    border-radius: 18px;
    padding: 20px;
}
.bhuban-blue {
    color: #55a5ff;
}
.stButton > button {
    background: #12345d;
    color: white;
    border: 1px solid #2862a1;
    border-radius: 10px;
}
[data-testid="stChatMessage"] {
    background: #111c2e;
    border: 1px solid #263750;
    border-radius: 14px;
    padding: 14px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 💠 Bhuban AI")
    st.caption("Ask. Learn. Explore.")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### Workspace")
    st.markdown("💬 AI Assistant")
    st.markdown("🕘 Chat History")
    st.markdown("⚙️ Settings")

    st.divider()

    st.markdown("### About Bhuban")
    st.markdown("📍 From Assam 🇮🇳")
    st.markdown("🏢 ONGC")
    st.caption("Bhuban Chandra Das")

    st.caption("Powered by Gemini")

# Main heading
st.markdown(
    '<h1>💠 Bhuban <span class="bhuban-blue">AI</span></h1>',
    unsafe_allow_html=True
)
st.caption("Your personal AI assistant")

# Two-column dashboard
left, right = st.columns([0.95, 1.25], gap="large")

with left:
    st.markdown('<div class="bhuban-card">', unsafe_allow_html=True)
    st.subheader("Meet Bhuban")

    st.image(
        "bhuban_character.png",
        use_container_width=True
    )

    st.markdown("### Bhuban Chandra Das")
    st.markdown("📍 Assam, India")
    st.markdown("🏢 ONGC")
    st.caption("Your friendly AI companion.")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown("## Your conversation")
    st.caption("Chat with Bhuban")

    if not st.session_state.messages:
        st.markdown("### What can I help you with today?")
        st.caption("Ask me anything. Let's get started!")

    # Display conversation
    chat_area = st.container(height=470)

    with chat_area:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # Input
    prompt = st.chat_input("Message Bhuban...")

    if prompt:
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        history = [
            {
                "role": "user" if m["role"] == "user" else "model",
                "parts": [{"text": m["content"]}]
            }
            for m in st.session_state.messages[:-1]
        ]

        with chat_area:
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("Bhuban is thinking..."):
                    try:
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
