# MEMO : Observações sobre o desafio Quake-Parser

## Tasks

- Construir um parser para o arquivo de log games.log;
- Construir um script que imprima um relatório de cada jogo (simplemente imprimindo o hash) e um ranking geral de kills por jogador;
- Construir uma API com qualquer Linguagem que busque o resultado do Game por ID.

## Notas sobre o Log

- Keys que serão essenciais para funcionamento do Parser: 
  - InitGame
    - Reseta Players, killCount,
    - Inicia um novo jogo
      - Não identifiquei uma key para a id_game, logo o mesmo seria gerado sequencialmente
  - ClientUserinfoChanged
    - Adiciona um player com _id \n nome_do_player_
  - Kill
    - Notifica uma kill com código INT : idKiller idVictim idMode 
      - Se código idKiller '1022', idVictim recebe -1 kill no killCount
      - Se código idKiller !== '1022', idKiller recebe +1 kill no killCount
  - ShutdownGame
    - Registra dados no id_game; 

## API

- getallgames: GET ; return all games in log
- getgame/~id_game: GET ; return a game by id_game
- getgamerank/~id_game: GET ; return a ranking of player's kills by id_game

## Planos

- Parser em Python
- API em FAST.API 
- Docker