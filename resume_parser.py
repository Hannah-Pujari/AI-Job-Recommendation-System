
import pymupdf


SKILL_ALIASES = {
    "Python": ["python"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript", "java script"],
    "Java": ["java"],
    "SQL": ["sql", "mysql", "sqlite"],
    "Git": ["git", "github"],
    "FastAPI": ["fastapi", "fast api"],
    "Machine Learning": ["machine learning", "ml"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Excel": ["excel", "spreadsheets"],
    "React": ["react", "react.js"],
    "OOP": ["oop", "object-oriented", "object oriented"]
}


def extract_text_from_pdf(pdf_file):

    document = pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    try:
        text = ""

        for page in document:
            text += page.get_text()

        return text

    finally:
        document.close()


def extract_skills(text):

    searchable_text = text.lower()

    detected_skills = []

    for skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            if alias in searchable_text:
                detected_skills.append(skill)
                break

    return detected_skills
