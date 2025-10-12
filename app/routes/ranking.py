# app/routes/ranking.py
from fastapi import APIRouter

from app.core import LOG_FILE

router = APIRouter()

@router.get("/")
def get_ranking():
    """
    Retorna o ranking global de kills (somando todos os jogos).
    """
    return {"ranking": service.ranking()}
