# app/routes/ranking.py
from fastapi import APIRouter
from app.repositories import GameRepository
from app.services import GameService
from app.schemas import RankingSchema
from app.core import LOG_FILE

repo = GameRepository(str(LOG_FILE))
repo.load()
service = GameService(repo)

router = APIRouter()

@router.get("/", response_model=RankingSchema)
def get_ranking():
    """
    Retorna o ranking global de kills (somando todos os jogos).
    """
    return {"ranking": service.ranking()}
