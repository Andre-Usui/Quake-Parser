# app/routes/ranking.py
from fastapi import APIRouter, HTTPException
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

@router.get("/{game_id}", response_model=RankingSchema)
def get_ranking_by_game(game_id: int):
    """
    Retorna o ranking de kills de um único jogo pelo ID.
    """
    game = service.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")

    # ranking do jogo específico
    ranking = game.get("kills", {})
    return {"ranking": ranking}