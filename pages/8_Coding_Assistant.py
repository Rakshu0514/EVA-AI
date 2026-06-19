from utils import footer
import streamlit as st
from theme import load_css

from gemini_helper import ask_ai

st.set_page_config(
    page_title="Coding Assistant",
    page_icon="💻",
    layout="wide"
)

load_css()

st.title("💻 Coding Assistant")

st.info(
    """
Debug Code, Explain Code,
Generate Projects and DSA Questions.
"""
)

code = st.text_area(
    "Paste Code Here"
)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "🐞 Debug Code",
        key="debug_code"
    ):

        prompt = f"""
        Debug this code and explain the errors:

        {code}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

with col2:

    if st.button(
        "📖 Explain Code",
        key="explain_code"
    ):

        prompt = f"""
        Explain this code line by line:

        {code}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

st.markdown("---")

role = st.text_input(
    "Target Role (Python Developer, AIML Engineer etc.)"
)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "🎯 DSA Questions",
        key="dsa_questions"
    ):

        prompt = f"""
        Generate 20 DSA interview questions
        for {role}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

with col2:

    if st.button(
        "🚀 Project Ideas",
        key="project_ideas"
    ):

        prompt = f"""
        Generate 10 project ideas
        for {role}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

footer()