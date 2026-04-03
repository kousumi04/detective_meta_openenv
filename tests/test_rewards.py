from detective_env import DetectiveEnv
from detective_env.graders import (
    accusation_reward,
    clamp_reward,
    contradiction_reward,
)


def test_accusation_reward_is_bounded() -> None:
    assert 0.0 <= accusation_reward(True) <= 1.0
    assert 0.0 <= accusation_reward(False) <= 1.0


def test_contradiction_reward_is_bounded() -> None:
    assert 0.0 <= contradiction_reward(True) <= 1.0
    assert 0.0 <= contradiction_reward(False) <= 1.0


def test_clamp_reward_always_bounded() -> None:
    assert clamp_reward(-1.5) == 0.0
    assert clamp_reward(0.3) == 0.3
    assert clamp_reward(2.0) == 1.0


def test_env_step_reward_bounded() -> None:
    env = DetectiveEnv()
    env.reset()

    result = env.step("pressure")

    assert 0.0 <= result.reward <= 1.0
