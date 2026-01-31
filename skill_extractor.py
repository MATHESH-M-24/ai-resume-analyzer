import spacy

try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = spacy.blank("en")

def extract_skills(text, skill_list):
    return [skill for skill in skill_list if skill in text.lower()]
