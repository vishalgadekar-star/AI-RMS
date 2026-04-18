from fastapi import FastAPI, UploadFile, File, Form
from typing import List
import os

from app.parser import *
from app.matcher import *

app = FastAPI()


@app.post("/match")
async def match(
    job_description: str = Form(...),
    job_skills: str = Form(...),
    files: List[UploadFile] = File(...)
):
    job_skills = [s.strip() for s in job_skills.split(",")]

    results = []
    job_role = detect_job_role(job_description)

    for file in files:
        path = f"temp_{file.filename}"

        with open(path, "wb") as f:
            f.write(await file.read())

        text = extract_text_from_pdf(path)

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

        role_score = 1.0 if job_role == candidate_role else 0.3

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
            "resume": file.filename,
            "score": final,
            "role": candidate_role,
            "years": years
        })

        os.remove(path)

    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "job_role": job_role,
        "results": results,
        "best_candidate": results[0] if results else None
    }