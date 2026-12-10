
import streamlit as st
from google import genai

st.set_page_config(
    page_title="DIONUX AI",
    page_icon="⚡",
    layout="centered"
)

st.title("⚡ DIONUX AI")
st.caption("Your AI assistant")

# Read the API key securely from Streamlit Secrets
api_key = st.secrets.get("GEMINI_API_KEY", "")

if not api_key:
    st.info("The AI connection is not set up yet. We will add it securely in the next step.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input(
    "Ask DIONUX AI anything...",
    disabled=not api_key
)

if prompt and api_key:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("DIONUX AI is thinking..."):
            try:
                client = genai.Client(api_key=api_key)

                history = [
                    {
                        "role": "user" if m["role"] == "user" else "model",
                        "parts": [{"text": m["content"]}]
                    }
                    for m in st.session_state.messages
                ]

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=history,
                    config={
                        "system_instruction": (
                            "You are DIONUX AI, a helpful, intelligent "
                            "and friendly AI assistant. Answer clearly, "
                            "accurately and in the user's language."
                        )
                    }
                )

                answer = response.text or "I couldn't generate an answer."
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception:
                st.error(
                    "Something went wrong with the AI connection. "
                    "We will check the setup."
                )
