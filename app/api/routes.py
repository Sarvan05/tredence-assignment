from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import Dict
from app.models.schemas import GraphCreateRequest, GraphRunRequest, GraphStateResponse
from app.core.engine import WorkflowEngine, Graph
from app.core.state import WorkflowState
from app.workflows.code_review import create_code_review_workflow
import uuid
import asyncio

router = APIRouter()

# In-memory storage
graphs: Dict[str, Graph] = {}
runs: Dict[str, WorkflowState] = {}

@router.post("/graph/create")
async def create_graph(request: GraphCreateRequest):
    graph_id = str(uuid.uuid4())
    
    if request.workflow_name == "code_review":
        graph = create_code_review_workflow()
    else:
        # Fallback or dynamic creation logic could go here
        raise HTTPException(status_code=400, detail="Unknown workflow name")
        
    graphs[graph_id] = graph
    return {"graph_id": graph_id, "message": "Graph created successfully"}

@router.post("/graph/run")
async def run_graph(request: GraphRunRequest, background_tasks: BackgroundTasks):
    graph_id = request.graph_id
    if graph_id not in graphs:
        raise HTTPException(status_code=404, detail="Graph not found")
    
    graph = graphs[graph_id]
    engine = WorkflowEngine(graph)
    
    # Initialize state
    initial_state = WorkflowState(data=request.initial_state)
    run_id = str(uuid.uuid4())
    
    # Store initial state
    runs[run_id] = initial_state
    
    # Run synchronously for simplicity as per requirements, 
    # or we could make it async/background if it was long running.
    # The requirement says "Output: final state + a simple execution log".
    # So we'll await it here.
    
    try:
        final_state = await engine.run(initial_state)
        runs[run_id] = final_state # Update stored state
        return {
            "run_id": run_id,
            "final_state": final_state.data,
            "history": final_state.history
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/graph/state/{run_id}")
async def get_graph_state(run_id: str):
    if run_id not in runs:
        raise HTTPException(status_code=404, detail="Run not found")
    
    state = runs[run_id]
    return {
        "run_id": run_id,
        "state": state.data,
        "history": state.history
    }
