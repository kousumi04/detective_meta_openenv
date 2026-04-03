"""Benchmark-grade interrogation environment for Detective Interrogation OpenEnv."""

from typing import Optional

from detective_env.models import (
    EnvironmentState,
    Observation,
    ResetResult,
    StepResult,
    Suspect,
)
from detective_env.psychology import (
    apply_bluff,
    apply_pressure,
    contradiction_probability,
    recover_composure,
)
from detective_env.tasks import simple_theft


class DetectiveEnv:
    _AVAILABLE_ACTIONS = [
        "ask_direct",
        "pressure",
        "bluff_evidence",
        "compare_testimony",
        "switch_suspect",
        "accuse",
    ]

    def __init__(self, state: Optional[EnvironmentState] = None):
        base_state = state if state is not None else simple_theft()
        self._initial_state = base_state.model_copy(deep=True)
        self.state = base_state.model_copy(deep=True)

    def reset(self) -> ResetResult:
        self.state = self._initial_state.model_copy(deep=True)
        self.state.current_index = 0
        self.state.step_count = 0
        self.state.accusation_made = False
        self.state.solved = False
        self.state.clues_found.clear()
        return ResetResult(observation=self._build_observation())

    def step(self, action_type: str, target: Optional[str] = None) -> StepResult:
        if action_type not in self._AVAILABLE_ACTIONS:
            raise ValueError(f"Unsupported action_type: {action_type}")

        if self.state.accusation_made or self.state.step_count >= self.state.max_steps:
            return StepResult(
                observation=self._build_observation(
                    "The case is already closed, and no further interrogation can move it."
                ),
                reward=0.0,
                done=True,
                info="Episode already completed.",
            )

        suspect = self._get_current_suspect()
        reward = 0.0
        done = False
        info: Optional[str] = None
        last_response = ""

        if action_type == "ask_direct":
            reward = 0.1
            if suspect.lies:
                last_response = (
                    f"{suspect.name} repeats a polished version of the alibi, "
                    f"but the line about '{suspect.lies[0]}' lands a little too cleanly."
                )
            else:
                last_response = (
                    f"{suspect.name} answers directly, leaning on the alibi with measured calm: "
                    f"{suspect.alibi}"
                )
        elif action_type == "pressure":
            contradiction_revealed = apply_pressure(suspect)
            if contradiction_revealed:
                reward = 0.4
                clue = (
                    f"Under pressure, {suspect.name}'s timeline slips, and the room catches "
                    f"a contradiction between the steady alibi and the strain in their voice."
                )
                if clue not in self.state.clues_found:
                    self.state.clues_found.append(clue)
                last_response = (
                    f"{suspect.name} stiffens under the questioning, then hesitates just long enough "
                    "for the story to crack."
                )
            else:
                reward = 0.1
                last_response = (
                    f"{suspect.name} absorbs the pressure and doubles down on the original account."
                )
        elif action_type == "bluff_evidence":
            visible_crack = apply_bluff(suspect)
            if visible_crack:
                reward = 0.5
                clue = (
                    f"The bluff lands hard: {suspect.name} glances toward the door and offers "
                    "a panicked correction that does not match the earlier testimony."
                )
                if clue not in self.state.clues_found:
                    self.state.clues_found.append(clue)
                last_response = (
                    f"{suspect.name} reacts as if the missing evidence is already on the table."
                )
            else:
                reward = 0.1
                last_response = (
                    f"{suspect.name} studies the bluff, then answers with guarded restraint."
                )
        elif action_type == "compare_testimony":
            contradiction_score = contradiction_probability(suspect)
            if contradiction_score > 0.4:
                reward = 0.4
                clue = (
                    f"A timeline mismatch surfaces around {suspect.name}: the sequence of movements "
                    "no longer fits the rhythm of the night's official account."
                )
                if clue not in self.state.clues_found:
                    self.state.clues_found.append(clue)
                last_response = (
                    f"Side-by-side testimony leaves {suspect.name}'s version of events out of sync."
                )
            else:
                reward = 0.1
                last_response = (
                    f"The comparison turns up tension but no decisive fracture in {suspect.name}'s account."
                )
        elif action_type == "switch_suspect":
            recover_composure(suspect)
            self.state.current_index = (self.state.current_index + 1) % len(self.state.suspects)
            reward = 0.0
            next_suspect = self._get_current_suspect()
            last_response = (
                f"The interrogation focus shifts to {next_suspect.name}, while the previous suspect "
                "regains a sliver of control."
            )
        elif action_type == "accuse":
            culprit = next(person for person in self.state.suspects if person.is_culprit)
            self.state.accusation_made = True
            done = True
            if target == culprit.name:
                reward = 1.0
                self.state.solved = True
                last_response = (
                    f"The accusation lands on {culprit.name}, and the final silence in the room confirms "
                    "the hidden truth."
                )
                info = "Correct accusation."
            else:
                reward = 0.0
                self.state.solved = False
                accused_name = target if target is not None else "no one"
                last_response = (
                    f"The accusation against {accused_name} fails to lock the case; the real culprit remains "
                    "just out of reach."
                )
                info = "Incorrect accusation."

        self.state.step_count += 1
        if self.state.step_count >= self.state.max_steps and not done:
            done = True
            info = "Step limit reached."
            last_response = (
                f"{last_response} The clock runs out, and the interrogation window closes before the truth is pinned down."
            ).strip()

        reward = max(0.0, min(1.0, reward))
        return StepResult(
            observation=self._build_observation(last_response=last_response),
            reward=reward,
            done=done,
            info=info,
        )

    def _get_current_suspect(self) -> Suspect:
        return self.state.suspects[self.state.current_index]

    def _build_observation(self, last_response: str = "") -> Observation:
        suspect = self._get_current_suspect()
        time_remaining = max(self.state.max_steps - self.state.step_count, 0)
        return Observation(
            current_suspect=suspect.name,
            stress_level=suspect.stress,
            confidence_level=suspect.confidence,
            contradictions_found=len(self.state.clues_found),
            known_evidence=list(self.state.clues_found),
            last_response=last_response,
            time_remaining=time_remaining,
            available_actions=list(self._AVAILABLE_ACTIONS),
        )
