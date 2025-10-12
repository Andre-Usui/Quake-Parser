from fastapi import FastAPI

from app.core import LOG_FILE
from app.repositories import GameRepository
from app.routes import games, preview, ranking
from app.services import GameService

app = FastAPI()

repo = GameRepository(str(LOG_FILE))
repo.load()
service = GameService(repo)

app = FastAPI(title="Quake Parser API", version="1.0.0")
app.include_router(preview.router)
app.include_router(games.router, prefix="/games", tags=["Games"], dependencies=[])
app.include_router(ranking.router, prefix="/ranking", tags=["Ranking"])

@app.get("/health")
def health():
    return {"status": "ok"}