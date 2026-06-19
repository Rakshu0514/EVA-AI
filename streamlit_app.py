import streamlit as st

pg = st.navigation(
    [
        st.Page(
            "pages/0_Home.py",
            title="🏠 Home"
        ),

        st.Page(
            "pages/1_AI_Chat.py",
            title="🤖 AI Chat"
        ),
        st.Page(
            "pages/6_PDF_Assistant.py",
            title="📚 PDF Assistant"
        ),

        st.Page(
            "pages/2_Career_Advice.py",
            title="💼 Career Advice"
        ),

        st.Page(
            "pages/3_Resume_Analyzer.py",
            title="📄 Resume Analyzer"
        ),

        st.Page(
            "pages/4_Interview_Prep.py",
            title="🎯 Interview Prep"
        ),

        st.Page(
            "pages/5_Roadmap_Generator.py",
            title="🗺 Roadmap Generator"
        ),
        st.Page(
            "pages/7_Study_Assistant.py",
            title="🎓 Study Assistant"
        ),
        st.Page(
            "pages/8_Coding_Assistant.py",
            title="💻 Coding Assistant"
        ),
        st.Page(
            "pages/9_Settings.py",
            title="⚙️ Settings"
        )
    ]
)

pg.run()