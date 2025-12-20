import json

def extract_skills(resume_text, skills_file):
    resume_text = resume_text.lower()

    with open(skills_file, "r") as f:
        skills = json.load(f)

    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    return list(set(found_skills))
