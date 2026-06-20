from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="game-service", redirect_slashes=False)

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "game-service"}
