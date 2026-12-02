def grade_student(score: int, extra_credit: int = 0) -> str:
    """Возвращает буквенную оценку студента по баллу от 0 до 100."""
    if not isinstance(score, int) or isinstance(score, bool):
        raise ValueError("Score must be an integer")
    if not isinstance(extra_credit, int) or isinstance(extra_credit, bool):
        raise ValueError("Extra credit must be an integer")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    if extra_credit < 0:
        raise ValueError("Extra credit cannot be negative")

    total_score = min(100, score + extra_credit)

    if total_score >= 90:
        return "A"
    elif total_score >= 75:
        return "B"
    elif total_score >= 50:
        return "C"
    else:
        return "F"