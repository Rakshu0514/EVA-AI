from utils import footer
import streamlit as st
from theme import load_css

col1, col2 = st.columns([1,5])

with col1:
    st.image(
        "assets/logo.png",
        width=280
    )


st.sidebar.markdown(
    """
### 👩‍💻 Rakshanda Vanga

🎓 Final Year BTech AIML

🚀 AI Career Assistant
"""
)

st.set_page_config(
    page_title="EVA AI",
    page_icon="🚀",
    layout="wide"
)

load_css()

from gemini_helper import (
    generate_interview_questions
)

st.markdown(
    """
    <h1 style='
        color:#1B4332;
        text-align:center;
        margin-bottom:30px;
    '>
    🎯 Interview Preparation
    </h1>
    """,
    unsafe_allow_html=True
)
st.info(
    """
🎯 Generate technical, HR, and coding interview
questions for your target role.
"""
)

role = st.text_input(
    "Target Role"
)

if st.button(
    "Generate Questions"
):

    with st.spinner(
        "Generating Questions..."
    ):

        questions = (
            generate_interview_questions(
                role
            )
        )

    st.toast(
        "Questions Generated 🚀"
    )

    st.markdown(
        questions
    )

    st.download_button(
        "📥 Download Questions",
        questions,
        file_name="interview_questions.txt"
    )
footer()    

st.markdown("---")

st.markdown(
    """
    <center>

    Built by Rakshanda Vanga

    AI Career Assistant • 2026

    </center>
    """,
    unsafe_allow_html=True
)