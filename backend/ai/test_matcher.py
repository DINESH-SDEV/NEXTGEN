
from backend.ai.skill_matcher import calculate_skill_match

tests = [
    ("Python, React, SQL, HTML", "Python, React, SQL, HTML"),
    ("Python, React", "Python, React, SQL, HTML"),
    ("Python", "Python, React, SQL, HTML")
]

for student, required in tests:
    result = calculate_skill_match(student, required)

    print("Match:", result["match_percentage"], "%")
    print("Category:", result["match_category"])
    print("-----------------------")
