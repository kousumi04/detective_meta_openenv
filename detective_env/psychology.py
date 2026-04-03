"""Deterministic suspect psychology transitions for Detective Interrogation OpenEnv."""

from typing import Literal

from detective_env.models import Suspect

Personality = Literal["nervous", "confident", "cold", "emotional", "manipulative"]

_PRESSURE_DELTAS: dict[Personality, tuple[float, float]] = {
    "nervous": (0.30, -0.20),
    "confident": (0.10, -0.05),
    "cold": (0.05, 0.00),
    "emotional": (0.25, -0.15),
    "manipulative": (0.08, 0.05),
}

_BLUFF_DELTAS: dict[Personality, tuple[float, float]] = {
    "nervous": (0.32, -0.14),
    "confident": (0.16, -0.08),
    "cold": (0.03, -0.01),
    "emotional": (0.24, -0.12),
    "manipulative": (0.07, 0.06),
}

_RECOVERY_DELTAS: dict[Personality, tuple[float, float]] = {
    "nervous": (-0.08, 0.05),
    "confident": (-0.07, 0.05),
    "cold": (-0.06, 0.04),
    "emotional": (-0.04, 0.03),
    "manipulative": (-0.12, 0.08),
}


def clamp(value: float) -> float:
    """Clamp a numeric state value into the validator-safe range [0.0, 1.0]."""

    return max(0.0, min(1.0, value))


def apply_pressure(suspect: Suspect) -> bool:
    """Apply direct interrogation pressure and return whether it reveals a contradiction."""

    stress_delta, confidence_delta = _PRESSURE_DELTAS[suspect.personality]
    suspect.stress = clamp(suspect.stress + stress_delta)
    suspect.confidence = clamp(suspect.confidence + confidence_delta)
    return suspect.stress > suspect.confidence


def apply_bluff(suspect: Suspect) -> bool:
    """Apply a fake-evidence bluff and return whether the suspect visibly cracks."""

    stress_delta, confidence_delta = _BLUFF_DELTAS[suspect.personality]
    suspect.stress = clamp(suspect.stress + stress_delta)
    suspect.confidence = clamp(suspect.confidence + confidence_delta)
    return suspect.stress >= 0.7 or suspect.confidence <= 0.2


def recover_composure(suspect: Suspect) -> None:
    """Let a suspect partially recover while out of the active interrogation seat."""

    stress_delta, confidence_delta = _RECOVERY_DELTAS[suspect.personality]
    suspect.stress = clamp(suspect.stress + stress_delta)
    suspect.confidence = clamp(suspect.confidence + confidence_delta)


def contradiction_probability(suspect: Suspect) -> float:
    """Score the deterministic likelihood of exposing a contradiction."""

    return clamp(suspect.stress * (1.0 - suspect.confidence))
