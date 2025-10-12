from fastapi import APIRouter, HTTPException
from app.repositories import GameRepository
from app.services import GameService
from app.schemas import RankingSchema
from app.core import LOG_FILE

repo = GameRepository(str(LOG_FILE))

try:
    repo.load()
except FileNotFoundError:
    raise HTTPException(status_code=500, detail="Log file not found")
except Exception as e:
    raise HTTPException(status_code=500, detail=f"Error loading log file: {str(e)}")

service = GameService(repo)
router = APIRouter()


@router.get("/", response_model=RankingSchema)
def get_ranking():
    """
    Retorna o ranking global de kills (somando todos os jogos).
    """
    ranking = service.ranking()
    if not ranking:
        raise HTTPException(status_code=404, detail="No ranking available")
    return {"ranking": ranking}


@router.get("/{game_id}", response_model=RankingSchema)
def get_ranking_by_game(game_id: int):
    """
    Retorna o ranking de kills de um único jogo pelo ID.
    """
    game = service.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail=f"Game with ID {game_id} not found")

    ranking = game.get("kills", {})
    if not ranking:
        raise HTTPException(status_code=404, detail=f"No kills recorded for game ID {game_id}")

    return {"ranking": ranking}