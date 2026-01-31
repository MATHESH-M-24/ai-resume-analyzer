import streamlit as st
st.write("✅ APP FILE LOADED")
st.write("✅ If you see this, Streamlit Cloud is executing app.py")

import os
import streamlit as st
from resume_parser import extract_text
from skill_extractor import extract_skills
from job_matcher import match_resume

st.title("📄 AI Resume Analyzer")

BASE_DIR = os.path.dirname(__file__)
skills_path = os.path.join(BASE_DIR, "data", "skills.txt")

skills = open(skills_path).read().split(",")

resume = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
job_desc = st.text_area("Paste Job Description")

if resume and job_desc:
    resume_text = extract_text(resume)
    found_skills = extract_skills(resume_text, skills)
    score = match_resume(resume_text, job_desc)

    st.subheader("ATS Match Score")
    st.success(f"{score}%")

    st.subheader("Skills Found")
    st.write(found_skills)
