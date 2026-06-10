from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
app = FastAPI()

# Enable CORS so frontend (running on a different port) can call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # you can restrict to ["http://127.0.0.1:5500"] or React URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

# Root endpoint
@app.get("/")
def root():
    return {"message": "FastAPI backend is running!"}

# Example API endpoint
@app.get("/api/data")
def get_data():
    return {
        "name": "Mojo",
        "role": "Engineering Student",
        "status": "Learning FastAPI + Frontend 🚀"
    }

@app.post("/items/")
def create_item(item: Item):
    return {"message": "Item added!", "item": item}
