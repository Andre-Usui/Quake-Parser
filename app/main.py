from fastapi import FastAPI

from app.routes import games, preview, ranking

app = FastAPI()

app = FastAPI(title="Quake Parser API", version="1.0.0")
app.include_router(preview.router)
app.include_router(games.router, prefix="/games", tags=["Games"])
app.include_router(ranking.router, prefix="/ranking", tags=["Ranking"])

