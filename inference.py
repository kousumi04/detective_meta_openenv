import asyncio
import os
from typing import List, Optional

from detective_env.env import DetectiveEnv

TASK_NAME = "detective_interrogation"
BENCHMARK = "detective_openenv"
MAX_STEPS = 8
SUCCESS_SCORE_THRESHOLD = 0.6

API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
API_KEY = os.getenv("HF_TOKEN") or os.getenv("API_KEY")
LOCAL_IMAGE_NAME = os.getenv("LOCAL_IMAGE_NAME")


def log_start(task: str, env: str, model: str) -> None:
    print(f"[START] task={task} env={env} model={model}")


def log_step(step: int, action: str, reward: float, done: bool, error: Optional[str]) -> None:
    error_value = "null" if error is None else error.replace("\n", " ").strip()
    print(
        f"[STEP] step={step} action={action} reward={reward:.2f} "
        f"done={str(done).lower()} error={error_value}"
    )


def log_end(success: bool, steps: int, rewards: List[float]) -> None:
    reward_values = ",".join(f"{reward:.2f}" for reward in rewards)
    print(
        f"[END] success={str(success).lower()} steps={steps} rewards={reward_values}"
    )


def choose_action(env: DetectiveEnv) -> tuple[str, Optional[str]]:
    current_suspect = env.state.suspects[env.state.current_index]
    contradictions_found = len(env.state.clues_found)
    next_step_number = env.state.step_count + 1

    if contradictions_found >= 2:
        return "accuse", current_suspect.name
    if next_step_number % 3 == 0:
        return "switch_suspect", None
    if current_suspect.stress < 0.5:
        return "pressure", None
    if current_suspect.confidence > 0.4:
        return "bluff_evidence", None
    return "compare_testimony", None


async def main() -> None:
    rewards: List[float] = []
    success = False
    start_logged = False
    env: Optional[DetectiveEnv] = None

    try:
        _ = API_BASE_URL
        _ = LOCAL_IMAGE_NAME
        _ = API_KEY

        env = DetectiveEnv()
        env.reset()
        log_start(TASK_NAME, BENCHMARK, MODEL_NAME)
        start_logged = True

        for step_number in range(1, MAX_STEPS + 1):
            action_type, target = choose_action(env)
            action_label = (
                action_type
                if target is None
                else f"{action_type}:{target.replace(' ', '_')}"
            )

            try:
                result = env.step(action_type=action_type, target=target)
                reward = max(0.0, min(1.0, result.reward))
                rewards.append(reward)
                log_step(
                    step=step_number,
                    action=action_label,
                    reward=reward,
                    done=result.done,
                    error=None,
                )
                if result.done:
                    break
            except Exception as exc:
                rewards.append(0.0)
                log_step(
                    step=step_number,
                    action=action_label,
                    reward=0.0,
                    done=True,
                    error=str(exc),
                )
                break

        if env is not None:
            final_reward = rewards[-1] if rewards else 0.0
            success = final_reward >= SUCCESS_SCORE_THRESHOLD or env.state.solved
    except Exception:
        if not start_logged:
            log_start(TASK_NAME, BENCHMARK, MODEL_NAME)
            start_logged = True
        success = False
    finally:
        log_end(success=success, steps=len(rewards), rewards=rewards)


if __name__ == "__main__":
    asyncio.run(main())
