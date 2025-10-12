from fastapi import APIRouter, HTTPException
from app.repositories import GameRepository
from app.services import GameService
from app.schemas import GameSchema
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


@router.get("/", response_model=list[GameSchema])
def list_games():
    """
    Lista todos os jogos parseados.
    """
    games = service.list_games()
    if not games:
        raise HTTPException(status_code=404, detail="No games found")
    return games


@router.get("/{game_id}", response_model=GameSchema)
def get_game(game_id: int):
    """
    Retorna um jogo específico pelo ID (0-indexed).
    """
    game = service.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail=f"Game with ID {game_id} not found")
    return game


@router.post("/reload")
def reload_games():
    """
    Força recarregar (reparsear) o arquivo `games.log`.
    """
    try:
        games = service.reload()
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Log file not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing log file: {str(e)}")
    return {"total_games": len(games)}