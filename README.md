# Workflow Engine Assignment

A lightweight, Python-based workflow engine built with FastAPI. This system allows you to define, execute, and monitor workflows as a graph of connected nodes with support for shared state, branching, and looping.

## 📌 Overview

This project implements a simplified graph execution engine similar to LangGraph. It is designed to be modular, easy to understand, and extensible.

### Key Features
*   **Graph-Based Execution**: Define workflows as nodes (functions) and edges (transitions).
*   **Shared State**: A dictionary-like state object flows between nodes, allowing them to read and modify data.
*   **Branching & Looping**: Support for conditional edges allows for dynamic workflows (e.g., "retry until quality is met").
*   **Tool Registry**: A simple registry to decouple node logic from the tools they use.
*   **FastAPI Interface**: REST APIs to create, run, and monitor workflows.

## 📂 Project Structure

```
app/
├── api/
│   └── routes.py           # FastAPI endpoints
├── core/
│   ├── engine.py           # Core graph and execution logic
│   └── state.py            # Shared state definition
├── models/
│   └── schemas.py          # Pydantic models for API
├── registry/
│   └── tools.py            # Tool registry implementation
├── workflows/
│   └── code_review.py      # Sample "Code Review" workflow
└── main.py                 # Application entry point
```

## 🚀 How to Run

### Prerequisites
*   Python 3.8+
*   pip

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Sarvan05/tredence-assignment.git
    cd tredence-assignment
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Server

Start the FastAPI server using uvicorn:

```bash
uvicorn app.main:app --reload
```

The server will start at `http://127.0.0.1:8000`.

### Verifying the Installation

You can run the included test script to verify that everything is working correctly:

```bash
python test_engine.py
```

This script will:
1.  Create a new "Code Review" workflow graph.
2.  Run the graph with a sample code snippet.
3.  Print the execution logs and final state.

## 🛠️ Sample Workflow: Code Review Agent

The project includes a sample **Code Review** workflow (Option A from the assignment) to demonstrate the engine's capabilities.

**Nodes:**
1.  **`extract_functions`**: Parses the code to find function definitions.
2.  **`check_complexity`**: Calculates a mock complexity score.
3.  **`detect_issues`**: Scans for basic issues like "TODO" comments or print statements.
4.  **`suggest_improvements`**: Generates suggestions based on complexity and issues.

**Logic:**
*   The workflow loops through the analysis and improvement steps.
*   It uses a **conditional edge** to check a `quality_score`.
*   If `quality_score < threshold`, it loops back to `check_complexity`.
*   If `quality_score >= threshold`, it finishes.

## 🔌 API Endpoints

You can interact with the API via the Swagger UI at `http://127.0.0.1:8000/docs`.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/graph/create` | Create a new workflow graph instance. |
| `POST` | `/graph/run` | Execute a graph with an initial state. |
| `GET` | `/graph/state/{run_id}` | Retrieve the state and history of a specific run. |

## 🔮 Future Improvements

Given more time, here are the enhancements I would implement:

1.  **Persistence Layer**:
    *   Currently, graphs and run states are stored in memory. I would integrate **SQLite** or **PostgreSQL** to persist workflows and execution history across server restarts.

2.  **Async Execution & WebSockets**:
    *   For long-running workflows, the `/graph/run` endpoint should return immediately with a `run_id`.
    *   I would implement a background task worker (using `asyncio` or Celery) to process the graph.
    *   A **WebSocket** endpoint would stream logs and state updates to the client in real-time.

3.  **Dynamic Graph Definition**:
    *   Currently, the graph structure is defined in Python code. I would add support for defining graphs via a JSON configuration payload in the `/graph/create` endpoint, allowing for fully dynamic workflow creation.

4.  **Enhanced Error Handling**:
    *   Add more robust error handling within nodes to prevent a single failing node from crashing the entire workflow.

5.  **Visualizer**:
    *   Build a simple frontend to visualize the graph structure and the path taken during execution.
