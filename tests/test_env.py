from detective_env import DetectiveEnv


def test_reset_returns_not_done() -> None:
    env = DetectiveEnv()

    result = env.reset()

    assert result.done is False


def test_step_increments_step_count() -> None:
    env = DetectiveEnv()
    env.reset()

    env.step("ask_direct")

    assert env.state.step_count == 1


def test_accuse_action_ends_episode() -> None:
    env = DetectiveEnv()
    env.reset()
    culprit_name = env.state.suspects[0].name

    result = env.step("accuse", target=culprit_name)

    assert result.done is True


def test_reward_always_bounded_in_unit_interval() -> None:
    actions = [
        ("ask_direct", None),
        ("pressure", None),
        ("bluff_evidence", None),
        ("compare_testimony", None),
        ("switch_suspect", None),
        ("accuse", "Lena Mercer"),
    ]

    for action_type, target in actions:
        env = DetectiveEnv()
        env.reset()

        result = env.step(action_type, target=target)

        assert 0.0 <= result.reward <= 1.0
