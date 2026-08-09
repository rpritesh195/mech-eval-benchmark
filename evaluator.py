def evaluate_answer(predicted_answer: str, gold_keywords: list) -> dict:
    """
    Scores the predicted answer based on the presence of gold keywords.
    Returns a dict with score and feedback.
    1.0 = At least one critical keyword is present.
    """
    if not predicted_answer:
        return {"score": 0.0, "reason": "Empty answer"}

    predicted_lower = predicted_answer.lower()
    
    for kw in gold_keywords:
        if kw.lower() in predicted_lower:
            return {"score": 1.0, "reason": f"Matched keyword: '{kw}'"}

    return {"score": 0.0, "reason": "No keywords matched"}

if __name__ == "__main__":
    print(evaluate_answer("It is a process at constant volume.", ["constant volume"]))
