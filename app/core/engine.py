import asyncio
from typing import Callable, Dict, List, Optional, Union, Any
from app.core.state import WorkflowState
import inspect

# Type alias for a node function
# A node function takes state and returns a modified state (or partial update)
NodeFunction = Callable[[WorkflowState], Union[WorkflowState, Dict[str, Any]]]

class Node:
    def __init__(self, name: str, func: NodeFunction):
        self.name = name
        self.func = func

    async def execute(self, state: WorkflowState) -> WorkflowState:
        # Support both sync and async functions
        if inspect.iscoroutinefunction(self.func):
            result = await self.func(state)
        else:
            result = self.func(state)
        
        # If the result is a dict, update the state.data
        if isinstance(result, dict):
            state.data.update(result)
        elif isinstance(result, WorkflowState):
            state = result
            
        state.history.append(self.name)
        return state

class Edge:
    def __init__(self, source: str, target: str):
        self.source = source
        self.target = target

class ConditionalEdge:
    def __init__(self, source: str, condition: Callable[[WorkflowState], str]):
        self.source = source
        self.condition = condition

class Graph:
    def __init__(self):
        self.nodes: Dict[str, Node] = {}
        self.edges: Dict[str, Union[str, ConditionalEdge]] = {} # source -> target or conditional
        self.start_node: Optional[str] = None

    def add_node(self, name: str, func: NodeFunction):
        self.nodes[name] = Node(name, func)

    def set_entry_point(self, name: str):
        self.start_node = name

    def add_edge(self, source: str, target: str):
        self.edges[source] = target

    def add_conditional_edges(self, source: str, condition: Callable[[WorkflowState], str]):
        self.edges[source] = ConditionalEdge(source, condition)

    def get_node(self, name: str) -> Optional[Node]:
        return self.nodes.get(name)

    def get_next_node(self, current_node_name: str, state: WorkflowState) -> Optional[str]:
        if current_node_name not in self.edges:
            return None
        
        edge = self.edges[current_node_name]
        
        if isinstance(edge, str):
            return edge
        elif isinstance(edge, ConditionalEdge):
            return edge.condition(state)
        return None

class WorkflowEngine:
    def __init__(self, graph: Graph):
        self.graph = graph

    async def run(self, initial_state: WorkflowState) -> WorkflowState:
        if not self.graph.start_node:
            raise ValueError("Graph has no entry point")

        current_node_name = self.graph.start_node
        state = initial_state

        # Safety break for infinite loops in this simple implementation
        max_steps = 100 
        steps = 0

        while current_node_name and steps < max_steps:
            node = self.graph.get_node(current_node_name)
            if not node:
                raise ValueError(f"Node {current_node_name} not found")

            # Execute node
            state = await node.execute(state)
            
            # Determine next node
            current_node_name = self.graph.get_next_node(current_node_name, state)
            steps += 1
        
        return state
