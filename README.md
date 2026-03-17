# 🤖 AI Resume Screening System

## 🚀 Overview
This project is an AI-powered Resume Screening System that analyzes resumes against job descriptions using Natural Language Processing (NLP). It calculates match scores, identifies skill gaps, and provides hiring recommendations.

---

## 🎯 Features
- 📄 Upload Resume (PDF / DOCX)
- 📝 Input Job Description
- 🧠 Skill Extraction
- 📊 Match Score Calculation
- ✅ Skill Match Percentage
- ❌ Missing Skill Analysis
- 🎯 Hiring Recommendation (Selected / Not Selected)
- 🎨 Interactive Streamlit UI

---

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- NLTK (Text Processing)
- PyPDF2 (PDF Parsing)
- python-docx (DOCX Parsing)
- Streamlit (UI)




---

## 📂 Project Structure

AI_Resume_Screening/
│
├── data/
│ └── raw/
│ └── job_descriptions.csv
│
├── src/
│ ├── preprocessing.py
│ ├── skill_extraction.py
│ ├── similarity.py
│ └── recommender.py
│
├── app/
│ └── streamlit_app.py
│
├── main.py
└── requirements.txt


---

## ▶️ How to Run

### 1. Install dependencies

---

## 📊 How It Works

1. Resume is uploaded (PDF/DOCX)
2. Text is extracted and cleaned
3. Skills are identified using NLP
4. Job description is processed
5. Cosine similarity calculates match score
6. Skill gap analysis is performed
7. Final recommendation is generated

---

## 💡 Future Improvements
- 🔥 BERT-based semantic matching
- 📊 Visualization dashboards
- 🌐 Deployment on cloud
- 🏆 Resume ranking system
- 📄 PDF report generation

---

## 🎯 Use Case
- Recruiters for candidate screening
- Students for resume improvement
- Job portals for automation

---

## 👨‍💻 Author
Bhavani Lokesh