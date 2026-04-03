from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

from detective_env.env import DetectiveEnv
from detective_env.models import ResetResult, StepResult


class StepRequest(BaseModel):
    action_type: str
    target: Optional[str] = None


env = DetectiveEnv()

app = FastAPI(
    title="Detective Interrogation OpenEnv",
    version="1.0.0",
)


@app.post("/reset", response_model=ResetResult)
async def reset() -> ResetResult:
    return env.reset()


@app.post("/step", response_model=StepResult)
async def step(request: StepRequest) -> StepResult:
    return env.step(
        action_type=request.action_type,
        target=request.target,
    )


@app.get("/state")
async def state() -> dict:
    return {
        "status": "running",
        "step_count": env.state.step_count,
        "time_remaining": env.state.max_steps - env.state.step_count,
    }


@app.get("/")
async def root() -> dict:
    return {"message": "Detective Interrogation OpenEnv is live"}
