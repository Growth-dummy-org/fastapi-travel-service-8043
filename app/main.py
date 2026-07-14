from fastapi import FastAPI

from . import store
from .models import Travel

# build variant 2
app = FastAPI(title="Travel service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/travels")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/travels")
def create(item: Travel):
    store.add(item.name)
    return item
