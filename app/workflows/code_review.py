from app.core.engine import Graph
from app.core.state import WorkflowState
from app.registry.tools import registry, tool
import random

# --- Tools ---
@tool("complexity_checker")
def check_complexity_tool(code: str) -> int:
    """Simulates checking cyclomatic complexity."""
    # Mock logic: length of code determines complexity for this demo
    return len(code) // 10

@tool("issue_detector")
def detect_issues_tool(code: str) -> list:
    """Simulates detecting issues."""
    issues = []
    if "TODO" in code:
        issues.append("Found TODO comment")
    if "print" in code:
        issues.append("Found print statement")
    return issues

# --- Nodes ---

def extract_functions(state: WorkflowState) -> dict:
    print("--- Node: Extract Functions ---")
    # Mock extraction
    code = state.data.get("code", "")
    functions = [line for line in code.split("\n") if line.startswith("def ")]
    return {"functions": functions}

def check_complexity(state: WorkflowState) -> dict:
    print("--- Node: Check Complexity ---")
    code = state.data.get("code", "")
    complexity_tool = registry.get_tool("complexity_checker")
    score = complexity_tool(code)
    return {"complexity_score": score}

def detect_issues(state: WorkflowState) -> dict:
    print("--- Node: Detect Issues ---")
    code = state.data.get("code", "")
    issue_tool = registry.get_tool("issue_detector")
    issues = issue_tool(code)
    return {"issues": issues}

def suggest_improvements(state: WorkflowState) -> dict:
    print("--- Node: Suggest Improvements ---")
    issues = state.data.get("issues", [])
    complexity = state.data.get("complexity_score", 0)
    
    suggestions = []
    if complexity > 5:
        suggestions.append("Refactor to reduce complexity")
    if issues:
        suggestions.append(f"Fix {len(issues)} issues")
        
    # Simulate improvement by "fixing" the code (mocking quality improvement)
    # In a real loop, we might ask an LLM to rewrite code.
    # Here we just increment a quality score to eventually break the loop.
    current_quality = state.data.get("quality_score", 0)
    new_quality = current_quality + 2 # Improve by 2 points each iteration
    
    return {"suggestions": suggestions, "quality_score": new_quality}

# --- Graph Construction ---

def create_code_review_workflow() -> Graph:
    workflow = Graph()
    
    workflow.add_node("extract_functions", extract_functions)
    workflow.add_node("check_complexity", check_complexity)
    workflow.add_node("detect_issues", detect_issues)
    workflow.add_node("suggest_improvements", suggest_improvements)
    
    workflow.set_entry_point("extract_functions")
    
    workflow.add_edge("extract_functions", "check_complexity")
    workflow.add_edge("check_complexity", "detect_issues")
    workflow.add_edge("detect_issues", "suggest_improvements")
    
    # Branching/Looping logic
    def quality_gate(state: WorkflowState) -> str:
        quality = state.data.get("quality_score", 0)
        threshold = state.data.get("quality_threshold", 8)
        
        if quality >= threshold:
            print(f"Quality {quality} >= {threshold}. Finishing.")
            return None # End of workflow
        else:
            print(f"Quality {quality} < {threshold}. Looping back.")
            return "check_complexity" # Loop back
            
    workflow.add_conditional_edges("suggest_improvements", quality_gate)
    
    return workflow
