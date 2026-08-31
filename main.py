from fastapi import FastAPI, Query, HTTPException
from models import MenuResponse, MenuItem
from data import menu_items

app = FastAPI(
    title="Chai Point Menu API",
    description="Read only menu API for Chai Point kiosk and mobile app",
)


@app.get("/")
def root():
    return {"message": "Welcome to Chai Point Menu API"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(
    category: str | None = Query(None, description="Filter by chai, snack or combo")
):
    if category:
        filtered_items = [
            item for item in menu_items if item["category"] == category.lower()
        ]
        if not filtered_items:
            raise HTTPException(
                status_code=404, detail="No items found for this category"
            )
        return MenuResponse(count=len(filtered_items), items=filtered_items)

    return MenuResponse(count=len(menu_items), items=menu_items)


@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    item = next((item for item in menu_items if item["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
