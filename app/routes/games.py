from fastapi import APIRouter, HTTPException
from app.repositories import GameRepository
from app.services import GameService
from app.schemas import GameSchema
from app.core import LOG_FILE

# Reutiliza instâncias
repo = GameRepository(str(LOG_FILE))
repo.load()
service = GameService(repo)

router = APIRouter()

@router.get("/", response_model=list[GameSchema])
def list_games():
    """
    Lista todos os jogos parseados.
    """
    return service.list_games()


@router.get("/{game_id}", response_model=GameSchema)
def get_game(game_id: int):
    """
    Retorna um jogo específico pelo ID (0-indexed).
    """
    game = service.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game


@router.post("/reload")
def reload_games():
    """
    Força recarregar (reparsear) o arquivo `games.log`.
    """
    games = service.reload()
    return {"total_games": len(games)}