from fastapi import APIRouter, Depends, HTTPException
from app.core import LOG_FILE
from app.parser import Parser

router = APIRouter()


def get_parser() -> Parser:
    """Factory que retorna uma instância do Parser"""
    try:
        return Parser(LOG_FILE)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Log file not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error initializing parser: {str(e)}")


@router.get("/log/preview")
def preview_log(lines: int = 50, parser: Parser = Depends(get_parser)):
    """
    Retorna as primeiras `lines` linhas do log usando o Parser
    """
    try:
        games = parser.parse()
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Log file not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing log file: {str(e)}")

    if not games:
        raise HTTPException(status_code=404, detail="No games found in log")

    first_game_summary = games[0].to_dict() if hasattr(games[0], "to_dict") else games[0]
    return {"first_game_summary": first_game_summary, "lines": lines}
