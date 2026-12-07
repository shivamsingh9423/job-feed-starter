from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from .feed import load, search

app = FastAPI(title="Job Feed API")
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = True,
):
    return search(
        load(DATA_PATH),
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )
