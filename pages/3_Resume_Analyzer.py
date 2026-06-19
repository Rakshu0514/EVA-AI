# ====================================================
# TAB 2 : RESUME ANALYZER
# ====================================================
from utils import footer
import streamlit as st
from theme import load_css
import re
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="EVA AI",
    page_icon="🚀",
    layout="wide"
)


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


load_css()


from gemini_helper import (
    analyze_resume
)

@st.cache_data
def cached_resume_analysis(text):

    return analyze_resume(
        text
    )
    
from resume_parser import (
    extract_text_from_pdf
)

from report_generator import (
    generate_report
)

st.markdown(
    """
    <h1 style='
        color:#1B4332;
        text-align:center;
        margin-bottom:30px;
    '>
    📄 Resume Analyzer
    </h1>
    """,
    unsafe_allow_html=True
)
st.info(
    """
📄 Upload your resume and get ATS analysis,
missing skills detection, and improvement suggestions.
"""
)
uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"],
        key="resume_upload"
    )

job_description = st.text_area(
        "Paste Job Description"
    )

resume_text = ""


if uploaded_file:

    resume_text = extract_text_from_pdf(
        uploaded_file
    )
    
if st.button("Analyze Resume"):

    if not uploaded_file:

        st.warning(
            "Please upload a resume first."
        )

        st.stop()

    try:

        result = cached_resume_analysis(
            resume_text
        )

    except Exception:

        st.error(
            "Resume analysis failed."
        )

        st.stop()
        
    # ATS Score
    score_match = re.search(
                r"(\d+)/100",
                result
            )

    ats_score = (
                score_match.group(1)
                if score_match
                else "N/A"
            )
            
    ats_value = int(ats_score)

    if ats_value >= 80:

                st.success(
                    f"Excellent ATS Score: {ats_value}%"
                )

                st.info(
                    "🏆 Strong Resume"
                )

    elif ats_value >= 60:

                st.warning(
                    f"Good ATS Score: {ats_value}%"
                )

    else:

                st.error(
                    f"Low ATS Score: {ats_value}%"
                )

            # Resume Match Score
    resume_words = set(
                resume_text.lower().split()
            )

    job_words = set(
                job_description.lower().split()
            )

    matching_words = resume_words.intersection(
                job_words
            )

    if len(job_words) > 0:

                match_score = int(
                    (len(matching_words) / len(job_words)) * 100
                )

    else:

                match_score = 0

            # Skills Found
    skills_found = len(
                re.findall(
                    r"Python|Java|SQL|C\+\+|JavaScript",
                    result,
                    re.IGNORECASE
                )
            )

                        # Missing Skills Detection

    resume_words = set(
                word.lower()
                for word in resume_text.split()
            )

    job_words = set(
                word.lower()
                for word in job_description.split()
            )

    missing_skills_list = sorted(
                job_words - resume_words
            )

    missing_skills = len(
                missing_skills_list
            )

            # Dashboard
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
                "ATS Score",
                f"{ats_score}%"
            )

    col2.metric(
                "Skills Found",
                str(skills_found)
            )

    col3.metric(
                "Missing Skills",
                str(missing_skills)
            )

    col4.metric(
                "Resume Match",
                f"{match_score}%"
            )
           
                        # Gauge Charts

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:

                fig1 = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=int(ats_score),
                        title={"text": "ATS Score"},
                        gauge={
                            "axis": {"range": [0, 100]},
                            "bar": {"color": "green"}
                        }
                    )
                )

                st.plotly_chart(
                    fig1,
                    use_container_width=True
                )

    with col_chart2:

                fig2 = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=match_score,
                        title={"text": "Resume Match"},
                        gauge={
                            "axis": {"range": [0, 100]},
                            "bar": {"color": "blue"}
                        }
                    )
                )

                st.plotly_chart(
                    fig2,
                    use_container_width=True
                )
                st.subheader(
                "Skills Distribution"
            )

    skills_data = {
                "Skill": [
                    "Python",
                    "SQL",
                    "Java"
                ],
                "Count": [
                    1,
                    1,
                    1
                ]
            }

    fig_skills = px.pie(
                skills_data,
                names="Skill",
                values="Count",
                title="Detected Skills"
            )

    st.plotly_chart(
                fig_skills,
                use_container_width=True
            )
            
            
    st.markdown("---")

    st.subheader("Resume Analysis")

    st.markdown(result)
            
    with st.expander(
                "📈 Resume Insights"
            ):

                st.write(
                "Strong programming foundation."
                )

                st.write(
                "Cloud skills recommended."
                )

                st.write(
                "Good project portfolio."
                )
            
                st.subheader(
                "Missing Skills"
                )

    if missing_skills_list:

                st.write(
                    missing_skills_list[:20]
                )

    else:

                st.success(
                    "No missing skills detected!"
                )
            # PDF Report
    generate_report(
                result,
                "resume_report.pdf"
            )

    with open(
                "resume_report.pdf",
                "rb"
            ) as file:

                st.download_button(
                    label="📥 Download PDF Report",
                    data=file,
                    file_name="resume_report.pdf",
                    mime="application/pdf"
                )
                
st.markdown("---")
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