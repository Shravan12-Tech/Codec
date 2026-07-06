SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "SQL",
    "MySQL",
    "SQLite",
    "MongoDB",
    "Git",
    "GitHub",
    "Power BI",
    "Excel",
    "Machine Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "AWS",
    "Docker"

]


def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in SKILLS:

        if skill.lower() in text:

            found_skills.append(skill)

    return list(set(found_skills))