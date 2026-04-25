from flask import Flask, request, render_template
from utils import extract_text_from_pdf, extract_skills

app = Flask(__name__)

# Load job description
with open("job_description.txt", "r") as f:
    jd_text = f.read().lower()

jd_skills = extract_skills(jd_text)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        file.save("temp.pdf")

        resume_text = extract_text_from_pdf("temp.pdf")
        resume_skills = extract_skills(resume_text)

        match = len(set(jd_skills) & set(resume_skills))
        score = (match / len(jd_skills)) * 100

        return render_template(
            "index.html", skills=resume_skills, score=round(score, 2)
        )

    return render_template("index.html", skills=None, score=None)


app.run(debug=True)
