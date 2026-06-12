def calculate_ats_score(text):

    skills_required = [
        "python",
        "django",
        "mysql",
        "html",
        "css",
        "javascript",
        "git",
        "github",
        "rest api"
    ]

    score = 0

    text = text.lower()

    found_skills = []

    for skill in skills_required:

        if skill in text:
            score += 10
            found_skills.append(skill)

    if score > 100:
        score = 100

    return {
        "score": score,
        "skills": found_skills
    }