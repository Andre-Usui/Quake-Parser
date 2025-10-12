# TODO 

[x] 1 - Gerar código base para estrutura mínima Python
  [x] 1.1 - requirements.txt
  [x] 1.2 - main.py
    [x] 1.2.1 - testar main.py
  [x] 1.3 - Dockerfile
  [x] 1.4 - requimerents.txt
  [x] 1.5 - docker-compose.yml
[x] 2 - Definir estratégias para Parser
  [x] 2.1 - Definir core para configs centrais
  [x] 2.2 - Definir models para obj GAME
  [x] 2.3 - Definir parser para leitura do log
    [x] 2.3.1 - Processar linha a linha
      [x] 2.3.2 - Identificar key's trigger necessários
        [x] 2.3.2.1 - ["InitGame", "ShutdownGame", "ClientUserinfoChanged", "kill"]
    [x] 2.3.2 - definir funções para cada key's trigger
      [x] 2.3.2.1 - InitGame: _start_new_game()
      [x] 2.3.2.2 - ShutdownGame: _close_current_game()
      [x] 2.3.2.3 - ClientUserinfoChanged: _process_client_info()
      [x] 2.3.2.4 - Kill: _process_kill()
[ ] 3 - Definir rotas para testes
  [ ] 3.1 - Definir test_parser
[x] 4 - Definir Routes para main.py
  [x] 4.1 - preview : GET para testes
  [x] 4.2 - getall : GET para lista de todos os GAMES
  [x] 4.3 - get/~id : GET para buscar GAMES por id
  [x] 4.4 - getrank/~id : Get para buscar GAMES por id e retornar lista de players em ordem de grandeza decrescente
[x] 5 - Definir Services para rotas
[x] 6 - Definir Repositories para manutenção de dados
[x] 7 - Realizar testes finais