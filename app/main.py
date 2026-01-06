from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.simulator import run_simulation
import math

app = FastAPI(title="Online Paging Algorithm")

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/compare")
async def compare(data: dict):
    min_cap = data["min_capacity"]
    max_cap = data["max_capacity"]
    urls = data["urls"].replace(",", " ").split()

    page = data.get("page", 1)
    page_size = data.get("page_size", 30)

    total_items = max_cap - min_cap + 1
    total_pages = math.ceil(total_items / page_size)

    start_cap = min_cap + (page - 1) * page_size
    end_cap = min(start_cap + page_size - 1, max_cap)

    results = {}

    for cap in range(start_cap, end_cap + 1):
        results[cap] = {
            "LRU": run_simulation(urls, cap, "LRU"),
            "LRU_SC": run_simulation(urls, cap, "LRU_SC")
        }

    return {
        "results": results,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages,
            "start_cap": start_cap,
            "end_cap": end_cap
        }
    }
