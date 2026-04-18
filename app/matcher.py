from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


# -------------------------------
# Skill matching
# -------------------------------
def skill_match(candidate_skills, job_skills):
    matched = set(candidate_skills) & set(job_skills)
    score = len(matched) / max(len(job_skills), 1)
    return {"matched_skills": list(matched), "score": round(score, 2)}


# -------------------------------
# Semantic similarity
# -------------------------------
def semantic_similarity(text1, text2):
    emb1 = model.encode([text1])
    emb2 = model.encode([text2])
    return round(float(cosine_similarity(emb1, emb2)[0][0]), 2)


# -------------------------------
# Project similarity
# -------------------------------
def project_similarity(project_text, job_desc):
    if not project_text:
        return 0.0
    return semantic_similarity(project_text, job_desc)


# -------------------------------
# Experience years score
# -------------------------------
def experience_year_score(years):
    if years >= 8:
        return 1.0
    elif years >= 5:
        return 0.8
    elif years >= 3:
        return 0.6
    elif years >= 1:
        return 0.4
    else:
        return 0.1


# -------------------------------
# Detect job role
# -------------------------------
def detect_job_role(job_description):
    job_description = job_description.lower()

    role_map = {
        "backend": ["java", "spring", "api", "backend"],
        "frontend": ["react", "html", "css"],
        "fullstack": ["full stack", "node", "react"],
        "devops": ["docker", "kubernetes", "aws"],
        "data": ["machine learning", "data"],
        "qa": ["testing", "automation"],
        "security": ["security", "penetration"],
        "logistics": ["logistics", "warehouse"]
    }

    scores = {role: sum(1 for k in kw if k in job_description) for role, kw in role_map.items()}
    return max(scores, key=scores.get)


# -------------------------------
# Detect resume role
# -------------------------------
def detect_resume_role(skills):
    role_map = {
        "backend": ["java", "spring", "node", "sql"],
        "frontend": ["html", "css", "javascript", "react"],
        "fullstack": ["java", "spring", "react", "node"],
        "devops": ["aws", "docker", "kubernetes"],
        "data": ["python", "machine learning"],
        "qa": ["testing", "selenium"],
        "security": ["security"],
        "logistics": ["logistics", "inventory"]
    }

    scores = {role: sum(1 for k in kw if k in skills) for role, kw in role_map.items()}
    return max(scores, key=scores.get)