# app/schemas.py
from pydantic import BaseModel
from typing import List, Dict


class GameSchema(BaseModel):
    game_id: int
    total_kills: int
    players: List[str]
    kills: Dict[str, int]


class RankingSchema(BaseModel):
    ranking: Dict[str, int]