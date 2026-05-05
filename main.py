from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


@app.get("/")
async def root():
    return {"message": "FastAPI is running"}


@app.get("/hello/{name}")
async def hello(name: str, title: str | None = None):
    if title:
        return {"message": f"Hello, {title} {name}"}
    return {"message": f"Hello, {name}"}


@app.post("/items/")
async def create_item(item: Item):
    total = item.price
    return {
        "item": item.model_dump(),
        "total": total
    }


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item, q: str | None = None):
    result = {
        "item_id": item_id,
        "item": item.model_dump()
    }
    if q:
        result["q"] = q
    return result