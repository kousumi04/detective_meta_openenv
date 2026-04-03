def accusation_reward(correct: bool) -> float:
    return 1.0 if correct else 0.0


def contradiction_reward(found: bool) -> float:
    return 0.4 if found else 0.1


def clamp_reward(value: float) -> float:
    return max(0.0, min(1.0, value))
