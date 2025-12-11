from pydantic import BaseModel
from typing import Dict, Any, List, Optional

class GraphCreateRequest(BaseModel):
    # For this simple assignment, we might just accept a "type" of workflow 
    # or a full definition. To keep it simple as per requirements, 
    # we'll allow creating a pre-defined workflow or a dynamic one.
    # For now, let's support creating the "code_review" workflow by name,
    # or a generic structure if we had a dynamic parser.
    workflow_name: str = "code_review" 
    # In a full engine, we'd take nodes/edges definitions here.

class GraphRunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

class GraphStateResponse(BaseModel):
    run_id: str
    state: Dict[str, Any]
    history: List[str]
    status: str
