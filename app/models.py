from collections import defaultdict
from typing import Set, Dict


class Game:
  def __init__(self, game_id: int):
    self.id: int = game_id
    self.total_kills: int = 0
    self.players: Set[str] = set()
    self.kills: Dict[str, int] = defaultdict(int)

  def add_player(self, name: str):
    if name and name != "<world>":
      self.players.add(name)

  def add_kill(self, killer: str, victim: str):
    """
    Atualiza total_kills, players e kills de acordo com a regra:
    - se killer == "<world>" então victim perde 1 kill
    - caso contrário killer ganha +1 kill
    """
    self.total_kills += 1
    # adiciona jogadores (não adicionar <world> como jogador)
    if killer != "<world>":
      self.players.add(killer)
      self.kills[killer] += 1
    else:
      # Quando <world> mata, o victim perde 1 kill
      self.kills[victim] -= 1

  def to_dict(self):
    """
    Converte o objeto em estrutura serializável
    """
    return {
      "game_id": self.id,
      "total_kills": self.total_kills,
      "players": sorted(list(self.players)),
      "kills": dict(self.kills),
    }