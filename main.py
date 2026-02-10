from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.issues import router as issues_router
from app.middleware.timing import timing_middleware

app = FastAPI(
    title="Issue Tracker API",
    version="0.1.0",
    description="A mini production-style API built with FastAPI",
)

app.middleware("http")(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  #
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

items = [
    {"id": 1, "name": "Item 1"},
    {"id": 2, "name": "Item 2"},
    {"id": 3, "name": "Item 3"},
]

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/v1/items")
def read_items():
    return items

@app.get("/api/v1/items/{items_id}")
def read_item(items_id: int):
    for item in items:
        if item["id"] == items_id:
            return item
    return {"error": "Item not found"}

@app.post("/api/v1/item")
def create_item(item: dict):
    item.append(item)
    return item




app.include_router(issues_router)
