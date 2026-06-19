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
    generate_roadmap
)

st.markdown(
    """
    <h1 style='
        color:#1B4332;
        text-align:center;
        margin-bottom:30px;
    '>
    🗺️ Career Roadmap Generator
    </h1>
    """,
    unsafe_allow_html=True
)
st.info(
    """
🗺 Create a personalized learning roadmap
for your dream job role.
"""
)

current_skills = st.text_area(
    "Current Skills"
)

target_role = st.text_input(
    "Target Role"
)

if st.button(
    "Generate Roadmap"
):

    with st.spinner(
        "Building Career Roadmap..."
    ):

        roadmap = generate_roadmap(
            current_skills,
            target_role
        )

    st.balloons()

    st.toast(
        "Roadmap Generated 🚀"
    )

    st.markdown(
        roadmap
    )

    st.download_button(
        "📥 Download Roadmap",
        roadmap,
        file_name="roadmap.txt"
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