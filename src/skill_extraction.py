import re

skills_list = [
    "python","java","sql","machine learning","deep learning",
    "nlp","tensorflow","pandas","numpy","excel","power bi",
    "html","css","javascript","react","aws","docker"
]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in skills_list:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found.append(skill)

    return found