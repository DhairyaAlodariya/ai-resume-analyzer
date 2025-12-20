# 🤖 AI Resume Analyzer

https://ai-resume-analyzer-d3cljibhuftbdjae7f9g5j.streamlit.app

An AI-powered Resume Analyzer that extracts skills from resumes and calculates a match score against a job description using **NLP & Machine Learning** techniques.

---

## 🚀 Features
- Upload resume in **PDF format**
- Extract resume text automatically
- Skill extraction using keyword matching
- Resume vs Job Description **match score**
- Interactive **Streamlit UI**
- Clean and modular project structure

---

## 🧠 Technologies Used
- **Python**
- **Streamlit**
- **Natural Language Processing (NLP)**
- **Scikit-learn**
- **PyPDF2**
- **Pandas**
- **Cosine Similarity**

---

## 📁 Project Structure
ai-resume-analyzer/
│
├── app.py # Streamlit app
├── requirements.txt # Dependencies
├── analyzer/
│ └── skill_extractor.py
├── parser/
│ └── resume_parser.py
├── ml/
│ └── similarity.py
├── data/
│ └── skills.json
└── .streamlit/
└── config.toml
<img width="1907" height="1031" alt="Screenshot 2025-12-20 184903" src="https://github.com/user-attachments/assets/f58fec0a-46b6-4a98-9a1b-57d11eebbbe8" />

## ▶️ How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/DhairyaAlodariya/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py

---

🧾 STEP 3: Add Output section (simple)

```md
 Output
- Match Score (%) between resume and job description
- Extracted skills from the resume
- Progress bar visualization

