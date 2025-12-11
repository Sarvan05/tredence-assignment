from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Workflow Engine Assignment")

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Workflow Engine"}
