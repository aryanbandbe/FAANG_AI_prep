def basic_feedback(user_answer, correct_answer):
    if user_answer.strip().lower() in correct_answer.lower():
        return {
            "score": 8,
            "message": "Good answer, but can be improved."
        }
    else:
        return {
            "score": 4,
            "message": "Incorrect or incomplete answer."
        }