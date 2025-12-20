import streamlit as st
from parser.resume_parser import extract_resume_text
from analyzer.skill_extractor import extract_skills
from ml.similarity import calculate_match_score

# ✅ MUST BE FIRST
st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

# ✅ CSS AFTER set_page_config
st.markdown("""
<style>

/* Whole app background */
.stApp {
    background-color: #0e1117;
}

/* Main title */
h1 {
    color: white;
    font-weight: 700;
}

/* Sub headers */
h2, h3 {
    color: #4fc3f7;
}

/* Text area */
textarea {
    background-color: #1e1e1e !important;
    color: white !important;
    border-radius: 8px;
}

/* File uploader box */
div[data-testid="stFileUploader"] {
    background-color: #1e1e1e;
    border: 1px solid #4fc3f7;
    border-radius: 10px;
    padding: 10px;
}

/* Metric card */
div[data-testid="metric-container"] {
    background-color: #1e1e1e;
    border-radius: 10px;
    padding: 15px;
}

/* Progress bar */
div[data-testid="stProgress"] > div {
    background-color: #4fc3f7;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Resume Analyzer")
st.caption("Analyze resume–job description match using NLP & ML")

# --- Layout ---
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("📄 Upload Resume")
    uploaded_resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

with right_col:
    st.subheader("📝 Job Description")
    job_description = st.text_area(
        "Paste Job Description here",
        height=200
    )
    analyze_btn = st.button("🔍 Analyze Resume")


st.divider()

if analyze_btn:
    if not uploaded_resume or not job_description:
        st.warning("Please upload a resume and paste job description.")
    else:
        with st.spinner("Analyzing resume..."):
            with open("temp_resume.pdf", "wb") as f:
                f.write(uploaded_resume.read())

            resume_text = extract_resume_text("temp_resume.pdf")
            skills = extract_skills(resume_text, "data/skills.json")
            match_score = calculate_match_score(resume_text, job_description)

        # Results UI (same as before)

    with st.spinner("Analyzing resume..."):
        with open("temp_resume.pdf", "wb") as f:
            f.write(uploaded_resume.read())

        resume_text = extract_resume_text("temp_resume.pdf")
        skills = extract_skills(resume_text, "data/skills.json")
        match_score = calculate_match_score(resume_text, job_description)

    # --- Results Section ---
    st.subheader("📊 Analysis Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Match Score",
            value=f"{match_score}%",
        )

        st.progress(min(int(match_score), 100))

    with col2:
        st.subheader("✅ Extracted Skills")
        if skills:
            st.write(skills)
        else:
            st.warning("No relevant skills detected.")

