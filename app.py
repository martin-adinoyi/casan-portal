"""Start the CASAN portal with FastAPI."""

from datetime import date
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

import config


PROJECT_DIR = Path(__file__).resolve().parent
app = FastAPI(title="CASAN Lokoja Diocese Portal")
app.mount(
    "/static",
    StaticFiles(directory=str(PROJECT_DIR / "static")),
    name="static",
)
templates = Jinja2Templates(directory=str(PROJECT_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Show the deaneries and link to any deanery that is open."""
    deaneries = list(config.DEANERIES.items())
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"deaneries": deaneries},
    )


@app.get("/deaneries/{deanery_slug}", response_class=HTMLResponse)
def deanery_page(request: Request, deanery_slug: str):
    """Show the application form for an open deanery."""
    deanery = config.DEANERIES.get(deanery_slug)
    if deanery is None:
        raise HTTPException(status_code=404, detail="Deanery not found.")

    if not deanery["live"]:
        return templates.TemplateResponse(
            request=request,
            name="unavailable.html",
            context={"deanery": deanery},
            status_code=200,
        )

    return templates.TemplateResponse(
        request=request,
        name="apply.html",
        context={
            "deanery": deanery,
            "parishes": config.PARISHES,
            "current_year": date.today().year,
        },
    )


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
