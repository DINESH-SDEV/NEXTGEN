
def calculate_skill_match(
    student_skills: str,
    required_skills: str
):
    student_list = [
        skill.strip().lower()
        for skill in student_skills.split(",")
        if skill.strip()
    ]

    required_list = [
        skill.strip().lower()
        for skill in required_skills.split(",")
        if skill.strip()
    ]

    if not required_list:
        return {
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0,
            "match_category": "Low Match"
        }

    matched_skills = [
        skill for skill in required_list
        if skill in student_list
    ]

    missing_skills = [
        skill for skill in required_list
        if skill not in student_list
    ]

    percentage = round(
        (len(matched_skills) / len(required_list)) * 100,
        2
    )

    if percentage >= 80:
        category = "Excellent Match"
    elif percentage >= 50:
        category = "Good Match"
    else:
        category = "Low Match"

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": percentage,
        "match_category": category
    }

def generate_skill_recommendations(missing_skills: list[str]):
    recommendations = []

    learning_resources = {
        "python": "Learn Python fundamentals and practice coding.",
        "fastapi": "Learn FastAPI and build REST APIs.",
        "react": "Learn React components, hooks and state.",
        "html": "Learn HTML structure and forms.",
        "css": "Learn CSS layouts and responsive design.",
        "javascript": "Learn JavaScript fundamentals and DOM.",
        "sql": "Learn SQL queries, joins and database design.",
        "mysql": "Learn MySQL database management.",
        "mongodb": "Learn MongoDB collections and queries."
    }

    for skill in missing_skills:
        recommendation = learning_resources.get(
            skill.lower(),
            f"Learn {skill} fundamentals and practice a project."
        )

        recommendations.append({
            "skill": skill,
            "recommendation": recommendation
        })

    return recommendations
