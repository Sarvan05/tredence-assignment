from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class WorkflowState(BaseModel):
    """
    Represents the shared state of the workflow.
    It's a flexible dictionary-like structure but using Pydantic for basic validation if needed.
    For this assignment, we'll keep it generic to support different workflows.
    """
    data: Dict[str, Any] = Field(default_factory=dict)
    # We can add metadata here if needed, e.g., run_id, step_history, etc.
    history: list[str] = Field(default_factory=list)

    class Config:
        arbitrary_types_allowed = True
