# Chai Point Menu API

Read-only FastAPI service that serves the Chai Point menu for kiosk and mobile clients. Menu data lives in memory (`data.py`); there is no database.

## Setup

Python 3.10+ recommended (`str | None` union syntax).

```bash
pip install -r requirments.txt
```

## Run

```bash
uvicorn main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

## Endpoints

| Method | Path | Description |
| ------ | ---- | ----------- |
| `GET` | `/` | Health-style welcome message |
| `GET` | `/menu` | Full menu, or filter with `?category=` |
| `GET` | `/menu/{item_id}` | Single item by numeric id |

### Filter by category

Categories in the sample data: `chai`, `snacks`, `combos` (compared case-insensitively).

```http
GET /menu?category=chai
```

Unknown categories return **404** with `"No items found for this category"`. Missing item ids return **404** with `"Item not found"`.

### Response shapes

Menu list:

```json
{
  "status": "success",
  "count": 2,
  "items": [
    {
      "id": 1,
      "name": "Masala Chai",
      "category": "chai",
      "price": 30.0,
      "description": "Classic Indian spiced tea with ginger and cardamom",
      "available": true
    }
  ]
}
```

Single item: the same `MenuItem` object (no wrapper). Items can be marked `available: false` (for example Vada Pav).

## Project layout

| File | Role |
| ---- | ---- |
| `main.py` | FastAPI app and routes |
| `models.py` | Pydantic models (`MenuItem`, `MenuResponse`) |
| `data.py` | In-memory menu (10 items) |
| `requirments.txt` | `fastapi`, `uvicorn[standard]` |
