import re
import spacy

from utils.skill_extractor import extract_skills

nlp = spacy.load("en_core_web_sm")


def parse_resume(text):

    data = {}

    # Name

    doc = nlp(text)

    data["name"] = ""

    for ent in doc.ents:

        if ent.label_ == "PERSON":

            data["name"] = ent.text

            break

    # Email

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    data["email"] = email[0] if email else ""

    # Phone

    phone = re.findall(
        r"\+?\d[\d\s\-]{8,15}",
        text
    )

    data["phone"] = phone[0] if phone else ""

    # Skills

    data["skills"] = extract_skills(text)

    # Education

    education_keywords = [

        "B.Tech",
        "M.Tech",
        "BCA",
        "MCA",
        "Bachelor",
        "Master",
        "Diploma",
        "Engineering",
        "Computer Science"

    ]

    education = []

    for item in education_keywords:

        if item.lower() in text.lower():

            education.append(item)

    data["education"] = education

    # Experience

    if "experience" in text.lower():

        data["experience"] = "Experienced"

    else:

        data["experience"] = "Fresher"

    return data