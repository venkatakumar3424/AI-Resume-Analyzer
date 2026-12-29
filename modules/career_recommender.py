
def recommend_careers(found_skills):

    careers = {
        "Python Developer": [
            "Python", "SQL", "Django", "Flask"
        ],

        "Web Developer": [
            "HTML", "CSS", "JavaScript", "React"
        ],

        "Data Analyst": [
            "Python", "SQL", "Excel", "Power BI"
        ],

        "Machine Learning Engineer": [
            "Python", "Machine Learning", "Data Science"
        ],

        "Java Developer": [
            "Java", "SQL"
        ],

        "Cloud Engineer": [
            "AWS", "Python", "Git"
        ]
    }

    recommendations = []

    for career, required_skills in careers.items():

        matched = []

        for skill in required_skills:
            if skill.lower() in [
                s.lower() for s in found_skills
            ]:
                matched.append(skill)

        percentage = (
            len(matched) / len(required_skills)
        ) * 100

        recommendations.append({
            "career": career,
            "match": round(percentage, 1),
            "matched_skills": matched,
            "missing_skills": [
                skill for skill in required_skills
                if skill not in matched
            ]
        })

    recommendations.sort(
        key=lambda x: x["match"],
        reverse=True
    )

    return recommendations
