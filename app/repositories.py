# app/repositories.py
import json
from typing import List, Optional
from app.parser import QuakeParser
from app.models import Game
from pathlib import Path


class GameRepository:
    """
    Repositório simples que carrega jogos do parser em memória.
    Pode ser estendido para persistência (JSON, SQLite, etc).
    """

    def __init__(self, log_path: str):
        self.log_path = log_path
        self._games: List[Game] = []

    def load(self) -> List[dict]:
        parser = QuakeParser(self.log_path)
        games = parser.parse()
        self._games = games
        return [g.to_dict() for g in games]

    def all(self) -> List[dict]:
        return [g.to_dict() for g in self._games]

    def get(self, game_id: int) -> Optional[dict]:
        if 0 <= game_id < len(self._games):
            return self._games[game_id].to_dict()
        return None

    # Extras: salvar em JSON para evitar parse repetido
    def save_to_json(self, dest: str):
        data = self.all()
        Path(dest).parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)

    def load_from_json(self, src: str) -> Optional[List[dict]]:
        if not Path(src).exists():
            return None
        with open(src, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        # data é uma lista de dicts; não populamos Game objects aqui
        return data