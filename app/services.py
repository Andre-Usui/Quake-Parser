# app/services.py
from collections import defaultdict
from typing import Dict, List, Optional
from app.repositories import GameRepository


class GameService:
    def __init__(self, repository: GameRepository):
        self.repo = repository

    def reload(self) -> List[dict]:
        """
        Reparseia o arquivo de log e atualiza o repositório em memória.
        """
        return self.repo.load()

    def list_games(self) -> List[dict]:
        return self.repo.all()

    def get_game(self, game_id: int) -> Optional[dict]:
        return self.repo.get(game_id)

    def ranking(self) -> Dict[str, int]:
        """
        Retorna ranking geral de kills por jogador (soma de todos os games).
        """
        ranks = defaultdict(int)
        for game in self.repo.all():
            for player, kills in game.get("kills", {}).items():
                ranks[player] += kills
        # ordenar decrescentemente por kills
        sorted_ranks = dict(sorted(ranks.items(), key=lambda x: x[1], reverse=True))
        return sorted_ranks