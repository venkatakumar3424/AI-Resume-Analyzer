
def calculate_resume_score(resume_text, found_skills):

    text = resume_text.lower()

    # 1. Skills Score (30 marks)
    skill_score = min(len(found_skills) * 5, 30)

    # 2. Education Score (20 marks)
    education_score = 20 if any(
        word in text for word in [
            "education", "b.tech", "bachelor",
            "degree", "university"
        ]
    ) else 0

    # 3. Projects Score (20 marks)
    project_score = 20 if any(
        word in text for word in [
            "projects", "project"
        ]
    ) else 0

    # 4. Experience Score (15 marks)
    experience_score = 15 if any(
        word in text for word in [
            "experience", "internship",
            "work history"
        ]
    ) else 0

    # 5. Summary Score (15 marks)
    summary_score = 15 if any(
        word in text for word in [
            "summary", "objective", "profile"
        ]
    ) else 0

    total_score = (
        skill_score +
        education_score +
        project_score +
        experience_score +
        summary_score
    )

    score_details = {
        "Skills": skill_score,
        "Education": education_score,
        "Projects": project_score,
        "Experience": experience_score,
        "Summary": summary_score
    }

    return total_score, score_details
