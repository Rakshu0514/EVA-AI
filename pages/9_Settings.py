from utils import footer
import streamlit as st
from theme import load_css

st.set_page_config(
    page_title="EVA AI Settings",
    page_icon="⚙️",
    layout="wide"
)

load_css()

st.title("⚙️ EVA AI Settings")

st.info(
    """
Customize your EVA AI profile.
    """
)

# --------------------------
# DEFAULT VALUES
# --------------------------

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "career_goal" not in st.session_state:
    st.session_state.career_goal = ""

if "skills" not in st.session_state:
    st.session_state.skills = ""

# --------------------------
# PROFILE FORM
# --------------------------

name = st.text_input(
    "👤 Your Name",
    value=st.session_state.user_name
)

goal = st.text_input(
    "🎯 Career Goal",
    value=st.session_state.career_goal
)

skills = st.text_area(
    "💻 Skills",
    value=st.session_state.skills,
    height=120
)

if st.button(
    "💾 Save Profile",
    key="save_profile"
):

    st.session_state.user_name = name
    st.session_state.career_goal = goal
    st.session_state.skills = skills

    st.success(
        "Profile Saved Successfully!"
    )

# --------------------------
# DISPLAY PROFILE
# --------------------------

st.markdown("---")

st.subheader("📋 Current Profile")

st.write(
    f"👤 Name: {st.session_state.user_name}"
)

st.write(
    f"🎯 Goal: {st.session_state.career_goal}"
)

st.write(
    f"💻 Skills: {st.session_state.skills}"
)

footer()