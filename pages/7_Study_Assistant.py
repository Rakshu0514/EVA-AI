from utils import footer
import streamlit as st
from theme import load_css

from gemini_helper import ask_ai

st.set_page_config(
    page_title="Study Assistant",
    page_icon="🎓",
    layout="wide"
)

load_css()

st.title("🎓 Study Assistant")

st.info(
    """
Generate Notes, MCQs,
Viva Questions and Exam Preparation Material.
"""
)

topic = st.text_input(
    "Enter Topic"
)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "📝 Generate Notes",
        key="study_notes"
    ):

        prompt = f"""
        Create detailed notes on:
        {topic}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

with col2:

    if st.button(
        "🎓 Viva Questions",
        key="study_viva"
    ):

        prompt = f"""
        Generate 20 viva questions on:
        {topic}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "📝 Generate MCQs",
        key="study_mcq"
    ):

        prompt = f"""
        Generate 15 MCQs on:
        {topic}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

with col2:

    if st.button(
        "📚 Exam Revision",
        key="study_revision"
    ):

        prompt = f"""
        Give exam revision notes for:
        {topic}
        """

        answer = ask_ai(prompt)

        st.markdown(answer)

footer()