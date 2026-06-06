from fastapi import FastAPI

app = FastAPI(
    title="WatchAgent Weather Monitor",
    description="Weather monitoring API for Ottawa, Toronto, and Vancouver.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "readings_stored": 0,
        "events_stored": 0,
    }