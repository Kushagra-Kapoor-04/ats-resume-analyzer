# AI ATS Resume Analyzer 🤖📄

An intelligent **Applicant Tracking System (ATS)** that analyzes resumes against job descriptions using **NLP, semantic analysis, and machine learning** — built with a **FastAPI** backend and **React** frontend.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3-06B6D4?logo=tailwindcss&logoColor=white)

---

## ✨ Features

| Feature | Description |
|---|---|
| **Resume Analysis** | Upload a resume (PDF/DOCX) and compare it against a job description |
| **Multi-Resume Ranking** | Upload multiple resumes and rank candidates by ATS score |
| **Keyword Matching** | TF-IDF based keyword extraction and comparison |
| **Semantic Similarity** | Sentence-Transformer embeddings for contextual matching |
| **Skill Gap Analysis** | Identifies matching and missing skills with weighted scoring |
| **Section Scoring** | Evaluates resume sections (Skills, Experience, Projects, Education) |
| **AI Content Detection** | Heuristic-based detection of AI-generated resume text |
| **Role Classification** | ML-based prediction of the candidate's best-fit job role |
| **PDF Report** | Download a professional PDF summary of the analysis |

---

## 🏗️ Architecture

```
ats-analyzer/
├── backend/
│   ├── main.py                    # FastAPI endpoints
│   ├── requirements.txt
│   └── utils/
│       ├── analyzer.py            # Orchestrator (weighted scoring)
│       ├── extractor.py           # PDF/DOCX text extraction
│       ├── preprocess.py          # NLTK tokenization & lemmatization
│       ├── keyword_engine.py      # TF-IDF keyword matching
│       ├── semantic_engine.py     # Sentence-Transformer similarity
│       ├── skill_gap.py           # Skill gap detection
│       ├── section_parser.py      # Resume section parsing
│       ├── experience_engine.py   # Experience matching
│       ├── role_classifier.py     # ML role prediction
│       ├── ai_detector.py         # AI content heuristics
│       ├── ranking_engine.py      # Multi-resume ranking
│       └── report_generator.py    # PDF report (reportlab)
│
└── frontend/
    ├── index.html
    ├── tailwind.config.js
    ├── postcss.config.js
    ├── vite.config.js
    └── src/
        ├── App.jsx                # Main dashboard
        ├── index.css              # Tailwind + glassmorphism
        └── components/
            ├── ScoreCard.jsx      # Animated score card
            └── ProgressBar.jsx    # Animated progress bar
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **Node.js 18+**
- **pip** and **npm**

### 1. Clone the Repository

```bash
git clone https://github.com/Kushagra-Kapoor-04/ats-resume-analyzer.git
cd ats-analyzer
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn main:app --reload
```

The API will be available at **http://127.0.0.1:8000** (docs at `/docs`).

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The app will be available at **http://localhost:5173**.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/analyze` | Analyze single resume vs job description |
| `POST` | `/rank` | Rank multiple resumes against a JD |
| `POST` | `/predict-role` | Predict job role from resume |
| `POST` | `/download-report` | Generate PDF analysis report |

---

## 🧮 Scoring Weights

| Component | Weight |
|-----------|--------|
| Semantic Similarity | 40% |
| Keyword Match | 30% |
| Skill Match | 20% |
| Section Quality | 10% |

---

## 🛠️ Tech Stack

**Backend:** Python · FastAPI · Sentence-Transformers · scikit-learn · NLTK · pdfplumber · python-docx · reportlab

**Frontend:** React 19 · Vite · TailwindCSS · Axios

---

## 📸 Screenshots

> Upload screenshots of your app here after running it locally.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙋 Author

Built by **Kusha** — [GitHub](https://github.com/Kushagra-Kapoor-04)
