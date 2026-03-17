import streamlit as st
import PyPDF2
from docx import Document

from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity

# -----------------------------
# Extract text from PDF
# -----------------------------
def extract_text_from_pdf(file):
    pdf = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""
    return text

# -----------------------------
# Extract text from DOCX
# -----------------------------
def extract_text_from_docx(file):
    doc = Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + " "
    return text

# -----------------------------
# UI Setup
# -----------------------------
st.set_page_config(page_title="AI Resume Screening", layout="centered")

st.title("🤖 AI Resume Screening System")
st.write("Upload Resume + Enter Job Description")

st.divider()

# -----------------------------
# Inputs
# -----------------------------
job_description = st.text_area("📝 Enter Job Description")

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF/DOCX)",
    type=["pdf", "docx"]
)

# -----------------------------
# PROCESS BUTTON
# -----------------------------
if st.button("🔍 Analyze"):

    if job_description.strip() == "":
        st.warning("Please enter job description")
        st.stop()

    if uploaded_file is None:
        st.warning("Please upload resume")
        st.stop()

    # -------------------------
    # Extract Resume Text
    # -------------------------
    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = extract_text_from_docx(uploaded_file)

    # -------------------------
    # Clean Text
    # -------------------------
    cleaned_resume = clean_text(resume_text)
    cleaned_job = clean_text(job_description)

    # -------------------------
    # Extract Skills
    # -------------------------
    resume_skills = extract_skills(cleaned_resume)
    job_skills = extract_skills(cleaned_job)

    # -------------------------
    # Layout: Skills Side-by-Side
    # -------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧠 Resume Skills")
        st.write(resume_skills)

    with col2:
        st.subheader("📌 Job Skills")
        st.write(job_skills)

    st.divider()

    # -------------------------
    # Match Score
    # -------------------------
    scores = compute_similarity(cleaned_resume, [cleaned_job])
    match_score = round(scores[0] * 100, 2)

    st.markdown(f"""
    ### 📊 Match Score  
    ## {match_score}%
    """)

    st.progress(int(match_score))

    st.divider()

    # -------------------------
    # Skill Match %
    # -------------------------
    matched = list(set(resume_skills) & set(job_skills))

    if len(job_skills) > 0:
        skill_match = round(len(matched) / len(job_skills) * 100, 2)
    else:
        skill_match = 0

    st.subheader("✅ Skill Match %")
    st.write(f"{skill_match}%")

    # -------------------------
    # Matching Skills
    # -------------------------
    st.subheader("✅ Matching Skills")
    st.write(matched)

    # -------------------------
    # Missing Skills
    # -------------------------
    missing = list(set(job_skills) - set(resume_skills))

    st.subheader("❌ Missing Skills")
    st.write(missing)

    st.divider()

    # -------------------------
    # Final Recommendation
    # -------------------------
    st.subheader("🎯 Recommendation")

    if match_score > 75:
        st.success("🎉 Strong Match - Highly Recommended")
    elif match_score > 50:
        st.warning("⚠️ Moderate Match - Improve Skills")
    else:
        st.error("❌ Low Match - Not Suitable")