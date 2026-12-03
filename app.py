"""app.py: starts the CASAN portal with FastAPI."""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

import config


app = FastAPI(title="CASAN Portal")


@app.get("/", response_class=HTMLResponse)
def home():
    """Show the same simple home message as the Flask version."""
    okene = config.DEANERIES["okene"]
    message = (
        f"CASAN Portal - {okene['name']} - "
        f"{len(config.PARISHES)} parishes loaded"
    )
    return HTMLResponse(content=message)


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
