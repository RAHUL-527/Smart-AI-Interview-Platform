import re

# Expandable skill dictionary
SKILL_SET = [
    "python", "java", "c", "c++", "sql", "mysql",
    "flask", "django", "html", "css", "javascript",
    "machine learning", "deep learning",
    "data science", "nlp", "opencv",
    "tensorflow", "pandas", "numpy",
    "react", "node.js", "git", "github"
]


def normalize_text(text):
    """
    Normalize text for consistent matching.
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_skills(resume_text):
    """
    Extract skills from resume text using rule-based matching.
    Returns a sorted list of unique skills.
    """

    if not resume_text:
        return []

    text = normalize_text(resume_text)
    found_skills = set()

    for skill in SKILL_SET:
        # Word boundary safe matching
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'

        if re.search(pattern, text):
            found_skills.add(skill)

    return sorted(found_skills)


def extract_skills_as_string(resume_text):
    """
    Returns skills as a comma-separated string (DB-friendly).
    """
    skills = extract_skills(resume_text)
    return ", ".join(skills)
