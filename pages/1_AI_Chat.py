from utils import footer
import streamlit as st
from theme import load_css

from gemini_helper import ask_ai

if "user_name" not in st.session_state:
    st.session_state.user_name = ""
st.set_page_config(
    page_title="EVA AI",
    page_icon="🤖",
    layout="wide"
)

load_css()

st.title("🤖 EVA AI")

st.caption(
    "Your Intelligent Personal Assistant"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"]
    ):

        st.markdown(
            msg["content"]
        )

prompt = st.chat_input(
    "Ask EVA anything..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner(
            "EVA is thinking..."
        ):

            response = ask_ai(
                prompt
            )

            st.markdown(
                response
            )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

footer()