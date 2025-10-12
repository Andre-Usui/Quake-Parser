import re
from collections import defaultdict

class Parser:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.games = []
        self.current_game = None
        self.players = {}  # mapeia client_id -> nome do jogador

    def parse(self):
        with open(self.filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                self._process_line(line)
        return self.games

    def _process_line(self, line: str):
        if "InitGame:" in line:
            self._start_new_game()
        elif "ShutdownGame:" in line:
            self._end_current_game()
        elif "ClientUserinfoChanged:" in line:
            self._process_client_info(line)
        elif "Kill:" in line:
            self._process_kill(line)

    def _start_new_game(self):
        self.current_game = {
            "total_kills": 0,
            "players": set(),
            "kills": defaultdict(int)
        }
        self.players = {}

    def _end_current_game(self):
        if self.current_game:
            self.current_game["players"] = list(self.current_game["players"])
            self.games.append(self.current_game)
            self.current_game = None

    def _process_client_info(self, line: str):
        match = re.search(r"ClientUserinfoChanged:\s+(\d+)\s+n\\([^\\]+)", line)
        if match:
            client_id, name = match.groups()
            self.players[client_id] = name
            if self.current_game:
                self.current_game["players"].add(name)

    def _process_kill(self, line: str):

        match = re.search(r"Kill:\s+(\d+)\s+(\d+)\s+\d+:\s+(.+)\s+killed\s+(.+)\s+by\s+(.+)", line)
        if not match:
            return

        killer_id, victim_id, killer_name, victim_name, mod = match.groups()
        self.current_game["total_kills"] += 1

        # adicionar jogadores válidos
        if killer_name != "<world>":
            self.current_game["players"].add(killer_name)
        self.current_game["players"].add(victim_name)

        # lógica de kills
        if killer_name == "<world>":
            self.current_game["kills"][victim_name] -= 1
        else:
            self.current_game["kills"][killer_name] += 1
