import re
from typing import List
from app.models import Game

class Parser:
    CLIENT_INFO_RE = re.compile(r"ClientUserinfoChanged:\s+(\d+)\s+n\\([^\\]+)")
    KILL_RE = re.compile(r"Kill:\s+(\d+)\s+(\d+)\s+\d+:\s+(.+?)\s+killed\s+(.+?)\s+by\s+(.+)")

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.games: List[Game] = []
        self._current_game: Game = None
        self._players = {} # mapeia client_id -> nome do jogador

    def parse(self) -> List[Game]:
        with open(self.filepath, "r", encoding="utf-8", errors="ignore") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line:
                    continue
                self._process_line(line)
        if self._current_game is not None:
            self._close_current_game()
        return self.games

    def _process_line(self, line: str):
        if "InitGame:" in line:
            self._start_new_game()
        elif "ShutdownGame:" in line:
            self._close_current_game()
        elif "ClientUserinfoChanged:" in line:
            self._process_client_info(line)
        elif "Kill:" in line:
            self._process_kill(line)

    def _start_new_game(self):
        game_id = len(self.games) + (0 if self._current_game is None else 1)
        self._current_game = Game(game_id=game_id)
        self._players = {}

    def _close_current_game(self):
        if self._current_game is not None:
            self.games.append(self._current_game)
            self._current_game = None
            self._players = {}

    def _process_client_info(self, line: str):
        m = self.CLIENT_INFO_RE.search(line)
        if not m:
            return
        client_id, name = m.groups()
        name = name.strip()
        self._players[client_id] = name
        if self._current_game:
            self._current_game.add_player(name)

    def _process_kill(self, line: str):
        m = self.KILL_RE.search(line)
        if not m or self._current_game is None:
            return
        killer_id, victim_id, killer_name, victim_name, mod = m.groups()
        killer_name = killer_name.strip()
        victim_name = victim_name.strip()

        if killer_id not in self._players and killer_name != "<world>":
            self._players[killer_id] = killer_name
        if victim_id not in self._players and victim_name != "<world>":
            self._players[victim_id] = victim_name

        self._current_game.add_kill(killer_name, victim_name)
