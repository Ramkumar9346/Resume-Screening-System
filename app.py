import os
from utils import extract_text_from_pdf, extract_skills

# Load job description
with open("job_description.txt", "r") as f:
    jd_text = f.read().lower()

jd_skills = extract_skills(jd_text)

results = []

for file in os.listdir("resumes"):
    path = os.path.join("resumes", file)
    resume_text = extract_text_from_pdf(path)
    resume_skills = extract_skills(resume_text)

    match = len(set(jd_skills) & set(resume_skills))
    score = (match / len(jd_skills)) * 100

    results.append((file, score))

# Sort results
results.sort(key=lambda x: x[1], reverse=True)

# Print
for name, score in results:
    print(f"{name} → Match Score: {score:.2f}%")