from fastapi import APIRouter, HTTPException

from app.core import LOG_FILE

router = APIRouter()

@router.get("/")
def list_games():
    """
    Lista todos os jogos parseados.
    """
    return service.list_games()


@router.get("/{game_id}")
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