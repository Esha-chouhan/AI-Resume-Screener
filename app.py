import streamlit as st
from pypdf import PdfReader
import re

st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screener")
st.write("Analyze your resume against job requirements.")

# Common technical skills
SKILLS = [
    "python", "java", "c++", "machine learning",
    "deep learning", "sql", "html", "css",
    "javascript", "react", "node.js", "mongodb",
    "data science", "nlp", "artificial intelligence",
    "aws", "git", "excel", "communication",
    "django", "flask", "pandas", "numpy"
]

def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text

def find_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, text):
            found.append(skill)

    return found

# Sidebar
st.sidebar.title("About Project")
st.sidebar.info(
    "Upload a PDF resume and compare "
    "its skills with a job description."
)

# Upload section
st.subheader("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)

# Job description
st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job requirements here",
    height=160,
    placeholder="Example: Python, SQL, Machine Learning..."
)

# Analyze button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload a PDF resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            resume_text = extract_text(uploaded_file)

            if not resume_text.strip():
                st.error("No readable text found in this PDF.")
            else:
                resume_skills = find_skills(resume_text)
                job_skills = find_skills(job_description)

                if not job_skills:
                    st.warning(
                        "No recognized skills found in the job description."
                    )
                else:
                    matched = [
                        skill for skill in job_skills
                        if skill in resume_skills
                    ]

                    missing = [
                        skill for skill in job_skills
                        if skill not in resume_skills
                    ]

                    score = (
                        len(matched) / len(job_skills)
                    ) * 100

                    st.divider()
                    st.subheader("3. Resume Analysis Results")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Matching Score",
                        f"{score:.1f}%"
                    )

                    col2.metric(
                        "Matched Skills",
                        len(matched)
                    )

                    col3.metric(
                        "Missing Skills",
                        len(missing)
                    )

                    st.progress(score / 100)

                    st.subheader("Skills Found in Resume")
                    st.write(
                        ", ".join(resume_skills)
                        if resume_skills else "No recognized skills found."
                    )

                    st.subheader("Matched Skills")
                    if matched:
                        st.success(", ".join(matched))
                    else:
                        st.info("No matching skills found.")

                    st.subheader("Missing Skills")
                    if missing:
                        st.warning(", ".join(missing))
                    else:
                        st.success("All recognized job skills matched!")

                    if score >= 50:
                        st.success("Status: Shortlisted")
                    else:
                        st.warning("Status: Needs Improvement")

        except Exception as e:
            st.error(f"Error analyzing resume: {e}")

st.divider()
st.caption("AI Resume Screener | Python + Streamlit + NLP-style Skill Matching")