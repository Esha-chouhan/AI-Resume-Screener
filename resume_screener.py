resumes = [
    {"name": "John", "skills": ["Python", "ML", "SQL"]},
    {"name": "Alice", "skills": ["Java", "HTML", "CSS"]},
    {"name": "Bob", "skills": ["Python", "Data Science", "ML"]}
]

required_skills = ["Python", "ML", "SQL", "NLP"]

print("\n===== AI RESUME SCREENER =====")

print("\nRequired Job Skills:")
print(", ".join(required_skills))

print("\n===== CANDIDATE RESULTS =====")

for candidate in resumes:
    candidate_skills = [
        skill.lower() for skill in candidate["skills"]
    ]

    matched = [
        skill for skill in required_skills
        if skill.lower() in candidate_skills
    ]

    missing = [
        skill for skill in required_skills
        if skill.lower() not in candidate_skills
    ]

    score = (len(matched) / len(required_skills)) * 100

    print("\nCandidate:", candidate["name"])
    print("Matching Score:", round(score, 2), "%")
    print("Matched Skills:", matched)
    print("Missing Skills:", missing)

    if score >= 50:
        print("Status: Shortlisted")
    else:
        print("Status: Not Shortlisted")