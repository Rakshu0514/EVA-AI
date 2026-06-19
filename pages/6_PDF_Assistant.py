from utils import footer
import streamlit as st
from theme import load_css

from pdf_helper import (
    extract_pdf_text
)

from gemini_helper import (
    ask_pdf
)

st.set_page_config(
    page_title="EVA AI",
    page_icon="🤖",
    layout="wide"
)

load_css()

st.title(
    "📚 PDF Assistant"
)

st.info(
    "Upload a PDF and ask questions."
)

uploaded_pdf = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_pdf:

    pdf_text = extract_pdf_text(
        uploaded_pdf
    )

    question = st.text_input(
        "Ask EVA about this PDF"
    )
    if st.button(
        "📄 Summarize PDF",
        key="pdf_summary"
    ):

        answer = ask_pdf(
        pdf_text,
        "Summarize this PDF."
    )

    st.success(answer)
    if st.button(
        "Ask PDF"
    ):

        with st.spinner(
            "Analyzing PDF..."
        ):

            answer = ask_pdf(
                pdf_text,
                question
            )

            st.success(
                answer
            )
    if st.button(
         "🎓 Generate Viva Questions",
        key="pdf_viva"
        ):

        answer = ask_pdf(
        pdf_text,
        "Generate 20 viva questions from this PDF."
            )

    st.success(answer)
    if st.button(
    "📝 Generate Quiz",
        key="pdf_quiz"
    ):
        answer = ask_pdf(
        pdf_text,
        "Generate 10 MCQ questions from this PDF."
    )

    st.success(answer)

footer()