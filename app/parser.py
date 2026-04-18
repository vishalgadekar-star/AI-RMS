from pdfminer.high_level import extract_text
import re
from datetime import datetime

# -------------------------------
# Extract text
# -------------------------------
def extract_text_from_pdf(file_path):
    return extract_text(file_path)


# -------------------------------
# Normalize text
# -------------------------------
def normalize_text(text):
    text = text.lower()

    replacements = {
        "html5": "html",
        "css3": "css",
        "js": "javascript",
        "node.js": "node",
        "react.js": "react",
        "spring boot": "spring"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text


# -------------------------------
# Extract experience section
# -------------------------------
def extract_experience(text):
    text = text.lower()
    for keyword in ["experience", "employment", "work history"]:
        if keyword in text:
            return text[text.find(keyword):]
    return text


# -------------------------------
# Extract projects
# -------------------------------
def extract_projects(text):
    text = text.lower()
    for keyword in ["project", "projects", "built", "developed", "created"]:
        if keyword in text:
            return text[text.find(keyword):]
    return ""


# -------------------------------
# Extract experience years
# -------------------------------
def extract_experience_years(text):
    text = text.lower()
    current_year = datetime.now().year

    matches = re.findall(
        r'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s*(\d{4}).*?(present|(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s*(\d{4}))',
        text
    )

    ranges = []
    for m in matches:
        start = int(m[1])
        end = current_year if "present" in m else int(m[-1])
        if end >= start:
            ranges.append((start, end))

    ranges.sort()
    merged = []

    for start, end in ranges:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    total = sum(end - start for start, end in merged)
    return min(total, 15)


# -------------------------------
# Skill categories (ROLE-BASED)
# -------------------------------
SKILL_CATEGORIES = {
    "backend": ["java", "spring", "node", "sql", "mongodb"],
    "frontend": ["html", "css", "javascript", "react", "angular"],
    "fullstack": ["java", "spring", "react", "node", "javascript"],
    "devops": ["aws", "docker", "kubernetes", "jenkins"],
    "data": ["python", "machine learning", "pandas", "numpy"],
    "qa": ["testing", "selenium", "automation"],
    "security": ["security", "cctv", "network security"],
    "logistics": ["logistics", "inventory", "supply chain", "warehouse"],
    "general": ["leadership", "analysis"]
}


# -------------------------------
# Extract skills
# -------------------------------
def extract_skills(text):
    text = normalize_text(text)
    found = set()

    for skills in SKILL_CATEGORIES.values():
        for skill in skills:
            if re.search(r'\b' + re.escape(skill) + r'\b', text):
                found.add(skill)

    return list(found) if found else ["general"]