import os
from app.parser import Parser

def test_process_line(tmp_path):
  # cria um arquivo de log temporário
  log_file = tmp_path / "games.log"
  log_file.write_text(
"""
0:00 InitGame: some data
20:54 Kill: 1022 2 22: <world> killed Isgalamido by MOD_TRIGGER_HURT
20:59 ShutdownGame:
""")

  parser = Parser(str(log_file))
  games = parser.parse()

  # Espera 1 jogo
  assert len(games) == 1
  game = games[0]
# Verificar estrutura do dicionário retornado
  assert "game_id" in game
  assert "total_kills" in game
  assert "players" in game
  assert "kills" in game

  # Verificar contagem de kills
  assert game["total_kills"] == 1      # Inclui kills do <world>
  assert game["players"] == ["Isgalamido"]
  assert game["kills"]["Isgalamido"] == -1  # Morte por <world> → -1 kill