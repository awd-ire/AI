import re

STOPWORDS = {
    "the", "and", "is", "in", "to", "of", "a", "for", "on",
    "with", "as", "by", "an", "at", "from"
}

def extract_keywords(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return set(w for w in words if w not in STOPWORDS and len(w) > 2)


def calculate_ats_score(resume, jd):
    resume_words = extract_keywords(resume)
    jd_words = extract_keywords(jd)

    if not jd_words:
        return 0

    match = resume_words.intersection(jd_words)

    score = (len(match) / len(jd_words)) * 100
    return round(score, 2)