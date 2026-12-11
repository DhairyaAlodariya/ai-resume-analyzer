# AI Resume Analyzer

> A Streamlit application that compares a PDF resume with a job description, extracts relevant skills, and produces a TF-IDF/cosine-similarity match score.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Live demo](https://img.shields.io/badge/Live%20demo-Open%20app-00A67E?logo=streamlit&logoColor=white)](https://ai-resume-analyzer-d3cljibhuftbdjae7f9g5j.streamlit.app)

## Features

- Upload a resume in PDF format.
- Extract text from the resume using PyPDF2.
- Identify skills from a maintainable JSON skills list.
- Compare resume and job-description text with TF-IDF and cosine similarity.
- View the match score and extracted skills in a Streamlit interface.

## Tech Stack

| Area | Technology |
| --- | --- |
| UI | Streamlit |
| PDF parsing | PyPDF2 |
| NLP scoring | scikit-learn TF-IDF + cosine similarity |
| Data handling | Pandas, NumPy |

## Project Structure

```text
ai-resume-analyzer/
├── app.py                       # Streamlit entry point
├── analyzer/
│   └── skill_extractor.py       # Keyword-based skills extraction
├── parser/
│   ├── resume_parser.py         # PDF text extraction
│   └── jd_parser.py             # Job-description helpers
├── ml/
│   └── similarity.py            # TF-IDF similarity scoring
├── data/
│   ├── skills.json              # Skills vocabulary
│   └── sample_resume.pdf        # Sample input
├── requirements.txt
└── .streamlit/config.toml
```

## Run Locally

### Prerequisites

- Python 3.10 or newer
- pip

### Setup

```bash
git clone https://github.com/DhairyaAlodariya/ai-resume-analyzer.git
cd ai-resume-analyzer

python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app will be available at the URL printed by Streamlit, usually `http://localhost:8501`.

## How It Works

1. The user uploads a PDF resume and pastes a job description.
2. The app extracts resume text and matches configured skills from `data/skills.json`.
3. Both documents are transformed into TF-IDF vectors.
4. Cosine similarity is converted to a percentage match score.

> The score is an informational text-similarity signal, not a hiring decision or a substitute for human review.

## Live Demo

Open the deployed app: [AI Resume Analyzer](https://ai-resume-analyzer-d3cljibhuftbdjae7f9g5j.streamlit.app)

## Preview

<img width="1200" alt="AI Resume Analyzer interface" src="https://github.com/user-attachments/assets/f58fec0a-46b6-4a98-9a1b-57d11eebbbe8" />

## License

This project is intended for educational and portfolio use.
