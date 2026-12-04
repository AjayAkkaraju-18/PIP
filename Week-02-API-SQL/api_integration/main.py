import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data.json"
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Veggie Store API")


# ---------- Models ----------
class VegetableIn(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., ge=0)
    unit: str = "kg"
    stock: int = Field(0, ge=0)
    emoji: str = "🥕"
    description: str = ""


class Vegetable(VegetableIn):
    id: int


# ---------- JSON file helpers ----------
def read_data() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def write_data(items: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)


def find_index(items: list[dict], item_id: int) -> int:
    for i, item in enumerate(items):
        if item["id"] == item_id:
            return i
    raise HTTPException(status_code=404, detail="Vegetable not found")


# ---------- CRUD routes ----------
@app.get("/api/vegetables", response_model=list[Vegetable])
def get_all():
    return read_data()


@app.get("/api/vegetables/{item_id}", response_model=Vegetable)
def get_one(item_id: int):
    items = read_data()
    return items[find_index(items, item_id)]


@app.post("/api/vegetables", response_model=Vegetable, status_code=201)
def create(veg: VegetableIn):
    items = read_data()
    new_id = max((i["id"] for i in items), default=0) + 1
    new_item = {"id": new_id, **veg.model_dump()}
    items.append(new_item)
    write_data(items)
    return new_item


@app.put("/api/vegetables/{item_id}", response_model=Vegetable)
def update(item_id: int, veg: VegetableIn):
    items = read_data()
    idx = find_index(items, item_id)
    items[idx] = {"id": item_id, **veg.model_dump()}
    write_data(items)
    return items[idx]


@app.delete("/api/vegetables/{item_id}")
def delete(item_id: int):
    items = read_data()
    idx = find_index(items, item_id)
    removed = items.pop(idx)
    write_data(items)
    return {"message": f"Deleted {removed['name']}"}


# ---------- Frontend ----------
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")
