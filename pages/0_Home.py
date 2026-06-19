from utils import footer
import streamlit as st
from theme import load_css

st.set_page_config(
    page_title="EVA AI",
    page_icon="assets/logo.png",
    layout="wide"
)

load_css()

# ------------------------
# SIDEBAR
# ------------------------


st.sidebar.image(
    "assets/logo.png",
    width=280
)

st.sidebar.markdown("""
### 👩‍💻 Rakshanda Vanga

🎓 Final Year BTech AIML

🤖 EVA AI

📍 Pune, India
""")

st.sidebar.markdown("---")

st.sidebar.link_button(
    "💻 GitHub",
    "https://github.com/yourusername"
)

st.sidebar.link_button(
    "🔗 LinkedIn",
    "https://linkedin.com/in/yourprofile"
)

# ------------------------
# HOME PAGE
# ------------------------

st.title("🤖 EVA AI")

nav1, nav2, nav3, nav4, nav5 = st.columns(5)

with nav1:
    if st.button("🏠 Home", key="nav_home"):
        st.rerun()

with nav2:
    if st.button("🤖 AI Chat", key="nav_chat"):
        st.switch_page("pages/1_AI_Chat.py")

with nav3:
    if st.button("📚 PDF", key="nav_pdf"):
        st.switch_page("pages/6_PDF_Assistant.py")

with nav4:
    if st.button("📄 Resume", key="nav_resume"):
        st.switch_page("pages/3_Resume_Analyzer.py")

with nav5:
    if st.button("🎯 Interview", key="nav_interview"):
        st.switch_page("pages/4_Interview_Prep.py")

st.subheader(
    "Your Intelligent Personal Assistant"
)

st.caption(
    "Chat • Study • Code • Analyze • Organize"
)
st.markdown("## 🚀 Quick Actions")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("AI Features", "6+")

with col2:
    st.metric("Gemini AI", "Connected")

with col3:
    st.metric("PDF Assistant", "Active")

with col4:
    st.metric("EVA Version", "2.0")

st.markdown("---")

st.markdown("## ✨ Everything EVA Can Do")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🤖 AI Chat\n\nAsk anything instantly.")

with col2:
    st.info("📚 PDF Assistant\n\nUpload and chat with notes.")

with col3:
    st.info("📄 Resume Analyzer\n\nATS score and suggestions.")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🎯 Interview Prep\n\nPractice interviews.")

with col2:
    st.info("🗺 Roadmap Generator\n\nPersonalized learning plans.")

with col3:
    st.info("💻 Coding Assistant\n\nComing Soon")

st.markdown("---")

st.markdown("## Why EVA AI?")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Features", "6+")

with col2:
    st.metric("Gemini Powered", "✓")

with col3:
    st.metric("PDF Analysis", "Live")

st.markdown("---")

st.markdown("## About EVA AI")

st.write("""
EVA AI is a personal AI assistant built using
Google Gemini, Streamlit and Python.

It helps students and professionals with:

• AI Chat

• PDF Analysis

• Resume Review

• Interview Preparation

• Learning Roadmaps
""")

st.markdown("---")

st.markdown("## 🚀 Coming Soon")

st.success("🎓 Study Assistant")
st.success("💻 Coding Assistant")
st.success("📅 Productivity Planner")
st.success("🎤 Voice Assistant")


# ------------------------
# FOOTER
# ------------------------

footer()