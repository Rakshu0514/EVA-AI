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
    get_career_advice
)

st.markdown(
    """
    <h1 style='color:#1B4332;'>
    💼 Career Advice
    </h1>
    """,
    unsafe_allow_html=True
)
st.info(
    """
💡 Get personalized career guidance based on
your skills and future goals.
"""
)


name = st.text_input(
    "Your Name"
)

skills = st.text_input(
    "Skills"
)

goal = st.text_input(
    "Career Goal"
)

if st.button(
    "Generate Advice"
):

    try:

        result = get_career_advice(
            name,
            skills,
            goal
        )

        st.markdown(
            result
        )

    except Exception:

        st.error(
            "Unable to generate career advice. Please try again."
        )
        
    st.download_button(
    "📥 Download Advice",
    result,
    file_name="career_advice.txt"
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