# app/routers/games.py
from fastapi import APIRouter, Depends
from app.core import DATA_DIR, LOG_FILE
from app.parser import Parser

router = APIRouter()

def get_parser() -> Parser:
    """Factory que retorna uma instância do Parser"""
    return Parser(LOG_FILE)

@router.get("/log/preview")
def preview_log(parser: Parser = Depends(get_parser), lines: int = 50):
  """Retorna as primeiras `lines` linhas do log usando o Parser"""
  games = parser.parse()  # aqui você pode processar o arquivo completo
  return {"first_game_summary": games[0] if games else None}