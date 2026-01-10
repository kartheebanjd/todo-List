from contextlib import asynccontextmanager
from fastapi import FastAPI
from routes import router
from database import connect_to_db, close_db_connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Context manager to handle startup and shutdown events.
    Connects to the database on startup and closes the connection on shutdown.
    """
    await connect_to_db(app)
    yield
    await close_db_connection(app)

app = FastAPI(title="Todo API", docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app.include_router(router, prefix="/api")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    """Serve the main HTML file for the frontend."""
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
