from fastapi import FastAPI

app = FastAPI(title="play_finder_eb API")

@app.get("/health")
def health():
    return {"status": "ok"}
