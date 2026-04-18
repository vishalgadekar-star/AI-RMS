# 🚀 AI Resume Screening System (RMS)

## 📌 Overview

The **AI Resume Screening System (RMS)** is an intelligent backend service that automates candidate shortlisting by analyzing resumes against job descriptions using **Natural Language Processing (NLP)** and **semantic similarity (AI)**.

This system eliminates manual screening effort by:

* Extracting candidate details from resumes
* Identifying relevant skills and experience
* Classifying candidate roles
* Ranking candidates based on job fit

---

## 🎯 Key Features

### 🔹 Resume Parsing

* Extracts **name, email, phone**
* Parses **PDF resumes**
* Uses NLP (spaCy) for entity recognition

### 🔹 Skill Extraction

* Supports:

  * Technical skills (Java, Python, SQL, etc.)
  * Non-technical skills (Logistics, Security, Fitness, etc.)
* Domain-wise skill classification

### 🔹 Role Classification

Automatically classifies candidates into:

* Backend Developer
* Frontend Developer
* Security
* Logistics
* Fitness / Trainer
* Media / Editing
* Design (UI/UX)

---

### 🔹 AI-Based Matching

Uses:

* Sentence Transformers (`all-MiniLM-L6-v2`)
* Semantic similarity between:

  * Resume content
  * Job description

---

### 🔹 Smart Scoring System

Final score is computed using:

```text
Final Score = 
(0.4 × Skill Match) +
(0.3 × Semantic Similarity) +
(0.2 × Experience Score) +
(0.1 × Role Match)
```

---

### 🔹 Candidate Ranking

* Processes multiple resumes
* Ranks candidates
* Selects best fit
* Rejects irrelevant profiles

---

### 🔹 Edge Case Handling

* Empty or invalid resumes
* No skill matches
* Cross-domain candidates
* Missing experience
* Multiple candidates with same score

---

## 🧠 Tech Stack

| Component        | Technology            |
| ---------------- | --------------------- |
| Backend          | FastAPI               |
| Language         | Python                |
| NLP              | spaCy                 |
| AI Model         | sentence-transformers |
| PDF Parsing      | pdfminer              |
| API Testing      | Postman               |
| Deployment Ready | Yes                   |

---

## 📂 Project Structure

```text
recruitment-nlp/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── matcher.py       # Matching + scoring logic
│   ├── parser.py        # Resume parsing & extraction
│   ├── run_pipeline.py  # Testing pipeline
│   └── __init__.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 🔹 Step 1: Clone Repository

```bash
git clone https://github.com/vishalgadekar-star/AI-RMS.git
cd AI-RMS
```

---

### 🔹 Step 2: Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 🔹 Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 🔹 Step 4: Run Server

```bash
uvicorn app.main:app --reload
```

---

### 🔹 Server will run at:

```text
http://127.0.0.1:8000
```

---

## 🔌 API Usage

### 📍 Endpoint

```text
POST /match
```

---

### 📥 Request (form-data)

| Key             | Type | Description            |
| --------------- | ---- | ---------------------- |
| job_description | Text | Job description        |
| job_skills      | Text | Comma-separated skills |
| files           | File | Resume PDFs            |

---

### 📤 Response Example

```json
{
  "job_role": "backend",
  "results": [
    {
      "resume": "sample_resume1.pdf",
      "score": 0.77,
      "role": "backend",
      "years": 2
    }
  ],
  "best_candidate": {
    "resume": "sample_resume1.pdf",
    "score": 0.77,
    "role": "backend",
    "years": 2
  }
}
```

---

## 🧪 Testing (Postman)

1. Open Postman
2. Select **POST**
3. URL:

   ```
   http://127.0.0.1:8000/match
   ```
4. Go to **Body → form-data**
5. Add:

   * job_description (Text)
   * job_skills (Text)
   * files (File → upload PDF)
6. Click **Send**

---

## ⚠️ Known Limitations

* Role classification is rule-based (can be improved with ML)
* Skill matching depends on predefined keywords
* Experience extraction is approximate
* Semantic model may misinterpret unrelated domains

---

## 🚀 Future Enhancements

* 🔹 Advanced role classification (ML-based)
* 🔹 Project-based scoring
* 🔹 Better experience detection
* 🔹 Resume ranking dashboard (UI)
* 🔹 Spring Boot integration
* 🔹 Database support (PostgreSQL)
* 🔹 Authentication & user roles

---

## 💼 Real-World Use Cases

* Recruitment platforms
* HR automation systems
* Job portals
* Resume filtering tools

---

## 👨‍💻 Author

**Vishal Gadekar**

* GitHub: https://github.com/vishalgadekar-star
* Project: AI Resume Screening System

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share feedback!
