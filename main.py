from src.data_loader import load_all_resumes
from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity
from src.recommender import recommend_jobs

import pandas as pd

# Load resumes
resumes = load_all_resumes(r"C:\Users\Bhavani\OneDrive\Documents\Ml-project\ResumeScreening\data\raw\Resumes")
print(f"Loaded {len(resumes)} resumes")

# Load jobs
jobs_df = pd.read_csv(r"C:\Users\Bhavani\OneDrive\Documents\Ml-project\ResumeScreening\data\raw\job_description.csv")

# Test with first resume
resume_text = resumes[0]['text']

# Clean
cleaned = clean_text(resume_text)

# Skills
skills = extract_skills(cleaned)
print(" Skills:", skills)

# Similarity
scores = compute_similarity(cleaned, list(jobs_df['description']))

# Recommendations
top_jobs = recommend_jobs(scores, jobs_df)

print("\n Top Jobs:")
for job, score in top_jobs:
    print(f"{job} → {round(score*100,2)}%")

# Skill Gap
job_skills = jobs_df.iloc[0]['skills'].split()
missing = list(set(job_skills) - set(skills))

print("\n Missing Skills:", missing)