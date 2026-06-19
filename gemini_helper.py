import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def ask_ai(prompt):

    response = model.generate_content(
        prompt
    )

    return response.text


def get_career_advice(name, skills, goal):

    prompt = f"""
    Name: {name}
    Skills: {skills}
    Goal: {goal}

    Give personalized career advice.
    """

    return ask_ai(prompt)


def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    {resume_text}

    Give:
    - ATS Score
    - Skills Found
    - Missing Skills
    - Suggestions
    """

    return ask_ai(prompt)


def generate_interview_questions(role):

    prompt = f"""
    Generate 10 interview questions for:
    {role}
    """

    return ask_ai(prompt)


def generate_roadmap(skills, role):

    prompt = f"""
    Current Skills: {skills}

    Target Role: {role}

    Generate a 6-month roadmap.
    """

    return ask_ai(prompt)

def ask_pdf(pdf_text, question):

    prompt = f"""
    PDF Content:

    {pdf_text}

    User Question:

    {question}

    Answer only using the PDF.
    """

    response = model.generate_content(
        prompt
    )

    return response.text