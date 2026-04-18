from app.parser import *
from app.matcher import *

resumes = [
    "../sample_resume1.pdf",
    "../sample_resume2.pdf",
    "../sample_resume3.pdf",
    "../sample_resume4.pdf",
    "../sample_resume5.pdf"
]

job_description = "Looking for logistics and supply chain candidate"
job_skills = ["logistics", "inventory", "supply chain"]

job_role = detect_job_role(job_description)
print("Detected Job Role:", job_role)

results = []


def role_match_score(job_role, candidate_role):
    return 1.0 if job_role == candidate_role else 0.3


for resume in resumes:
    text = extract_text_from_pdf(resume)

    skills = extract_skills(text)
    candidate_role = detect_resume_role(skills)

    exp = extract_experience(text)
    proj = extract_projects(text)
    years = extract_experience_years(text)

    skill_score = skill_match(skills, job_skills)["score"]
    text_score = semantic_similarity(" ".join(skills), job_description)
    exp_score = semantic_similarity(exp, job_description)
    proj_score = project_similarity(proj, job_description)
    years_score = experience_year_score(years)
    role_score = role_match_score(job_role, candidate_role)

    final = round(
        (0.45 * skill_score) +
        (0.15 * exp_score) +
        (0.1 * text_score) +
        (0.1 * years_score) +
        (0.1 * proj_score) +
        (0.1 * role_score),
        2
    )

    results.append({
        "resume": resume,
        "score": final,
        "role": candidate_role,
        "years": years
    })

results.sort(key=lambda x: x["score"], reverse=True)

print("\nFINAL RESULTS:\n", results)