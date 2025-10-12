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
