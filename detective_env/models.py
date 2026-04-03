"""Pydantic schemas for the Detective Interrogation OpenEnv benchmark."""

from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


# Core Story Entities
class Suspect(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    is_culprit: bool = False
    stress: float = Field(..., ge=0.0, le=1.0)
    confidence: float = Field(..., ge=0.0, le=1.0)
    lies: List[str] = Field(default_factory=list)
    alibi: str
    personality: Literal[
        "nervous",
        "confident",
        "cold",
        "emotional",
        "manipulative",
    ] = "confident"


class Evidence(BaseModel):
    model_config = ConfigDict(extra="forbid")

    clue_id: str
    description: str
    linked_suspect: Optional[str]
    contradiction_strength: float = Field(..., ge=0.0, le=1.0)


# Agent Observation
class Observation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    current_suspect: str
    stress_level: float = Field(..., ge=0.0, le=1.0)
    confidence_level: float = Field(..., ge=0.0, le=1.0)
    contradictions_found: int = 0
    known_evidence: List[str] = Field(default_factory=list)
    last_response: str = ""
    time_remaining: int
    available_actions: List[str]


# API Response Models
class StepResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    observation: Observation
    reward: float = Field(..., ge=0.0, le=1.0)
    done: bool
    info: Optional[str] = None


class ResetResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    observation: Observation
    reward: float = 0.0
    done: bool = False


# Internal Environment State
class EnvironmentState(BaseModel):
    model_config = ConfigDict(extra="forbid")

    suspects: List[Suspect]
    current_index: int = 0
    step_count: int = 0
    max_steps: int = 8
    clues_found: List[str] = Field(default_factory=list)
    accusation_made: bool = False
    solved: bool = False
