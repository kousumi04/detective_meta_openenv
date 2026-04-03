from typing import Literal, Optional

from pydantic import BaseModel


class DetectiveAction(BaseModel):
    action_type: Literal[
        "ask_direct",
        "pressure",
        "bluff_evidence",
        "compare_testimony",
        "switch_suspect",
        "accuse",
    ]
    target: Optional[str] = None
