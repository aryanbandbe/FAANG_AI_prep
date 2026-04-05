import random

def get_question(data, category, level=None):
    questions = data.get(category, [])

    if not questions:
        return None

    # Filter only if level exists
    if level:
        if category == "DSA":
            questions = [q for q in questions if q.get("level") == level]
        elif category == "System Design":
            questions = [q for q in questions if q.get("difficulty") == level]

    return random.choice(questions) if questions else None