import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_workflow():
    print("1. Creating Graph...")
    resp = requests.post(f"{BASE_URL}/graph/create", json={"workflow_name": "code_review"})
    if resp.status_code != 200:
        print("Failed to create graph:", resp.text)
        return
    
    graph_id = resp.json()["graph_id"]
    print(f"Graph ID: {graph_id}")
    
    print("\n2. Running Graph...")
    initial_state = {
        "code": "def hello():\n    print('Hello')\n    # TODO: add more features",
        "quality_threshold": 5 
    }
    
    resp = requests.post(f"{BASE_URL}/graph/run", json={
        "graph_id": graph_id,
        "initial_state": initial_state
    })
    
    if resp.status_code != 200:
        print("Failed to run graph:", resp.text)
        return
        
    result = resp.json()
    print("Run Result:")
    print(json.dumps(result, indent=2))
    
    run_id = result["run_id"]
    
    print(f"\n3. Checking State for Run ID: {run_id}")
    resp = requests.get(f"{BASE_URL}/graph/state/{run_id}")
    print("State Result:")
    print(json.dumps(resp.json(), indent=2))

if __name__ == "__main__":
   
    time.sleep(2)
    test_workflow()
