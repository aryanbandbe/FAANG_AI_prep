def update_level(current_level, correct):
    levels = ["Beginner", "Intermediate", "Advanced"]

    idx = levels.index(current_level)

    if correct and idx < 2:
        return levels[idx + 1]

    if not correct and idx > 0:
        return levels[idx - 1]

    return current_level