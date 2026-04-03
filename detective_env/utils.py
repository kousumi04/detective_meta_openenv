def cinematic_clue(text: str) -> str:
    return f"Contradiction discovered: {text}"


def remaining_steps(max_steps: int, step_count: int) -> int:
    return max(0, max_steps - step_count)
