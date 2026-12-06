import streamlit as st
from google import genai
from helper import prepare_chat_history, stream_answer
import os 

# ---------- 1. PAGE CONFIG ----------
st.set_page_config(
    page_title="My Chat Assistant",
    page_icon="💬",
    layout="centered"
)


MODEL = "gemini-3.5-flash-lite"

# ---------- 2. SESSION STATE ----------
if "messages" not in st.session_state:
    st.session_state.messages = []


def clear_chat():
    st.session_state.messages = []



# ---------- 3. SIDEBAR: API KEY AND CLEAR BUTTON ----------
st.sidebar.header("⚙️ Settings")

api_key = st.sidebar.text_input(
    "Gemini API key",
    type="password"
) or os.getenv("GEMINI_API_KEY")

st.sidebar.caption(
    "Get a free key at aistudio.google.com/apikey"
)

st.sidebar.button(
    "🗑️ Clear chat",
    on_click=clear_chat,
    use_container_width=True
)


# ---------- 4. THE CHAT PAGE ----------
st.title("💬 My Chat Assistant")
st.caption("Powered by Google Gemini Flash-Lite")

if not st.session_state.messages:
    st.info("Say hello! Type a message at the bottom.")



# Show all previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])



# Wait for a new message
prompt = st.chat_input("Type your message...")


if prompt:

    if not api_key:
        st.error("Please paste your free Gemini API key in the sidebar.")
        st.stop()

    # Save and show the user's message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare conversation history
    history = prepare_chat_history(st.session_state.messages)


    # Ask Gemini and show the answer
    with st.chat_message("assistant"):
        try:
            client = genai.Client(api_key=api_key)

            answer = st.write_stream(
                stream_answer(client, history, MODEL)
            )

            # Save the answer
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"⚠️ Sorry, something went wrong: {error}")