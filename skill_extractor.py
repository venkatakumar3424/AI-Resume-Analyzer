
import re


SKILLS = [
    "Python", "Java", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning", "Data Science",
    "React", "Django", "Flask", "C++", "C",
    "Git", "Excel", "Power BI", "AWS"
]


def extract_skills(resume_text):

    found_skills = []

    text = resume_text.lower()

    for skill in SKILLS:

        pattern = (
            r"(?<!\w)" +
            re.escape(skill.lower()) +
            r"(?!\w)"
        )

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def match_job_skills(found_skills, job_description):

    job_text = job_description.lower()

    required_skills = []

    for skill in SKILLS:

        pattern = (
            r"(?<!\w)" +
            re.escape(skill.lower()) +
            r"(?!\w)"
        )

        if re.search(pattern, job_text):
            required_skills.append(skill)

    matched_skills = [
        skill for skill in required_skills
        if skill in found_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in found_skills
    ]

    if required_skills:

        match_percentage = (
            len(matched_skills) /
            len(required_skills)
        ) * 100

    else:
        match_percentage = 0

    return (
        matched_skills,
        missing_skills,
        match_percentage
    )
