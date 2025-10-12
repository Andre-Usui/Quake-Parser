# TODO 

[x] 1 - Gerar código base para estrutura mínima Python
  [x] 1.1 - requirements.txt
  [x] 1.2 - main.py
    [x] 1.2.1 - testar main.py
  [x] 1.3 - Dockerfile
  [x] 1.4 - requimerents.txt
  [x] 1.5 - docker-compose.yml
[ ] 2 - Definir estratégias para Parser
  [x] 2.1 - Definir core para configs centrais
  [x] 2.2 - Definir models para obj GAME
  [ ] 2.3 - Definir parser para leitura do log
    [x] 2.3.1 - Processar linha a linha
      [x] 2.3.2 - Identificar key's trigger necessários
        [x] 2.3.2.1 - ["InitGame", "ShutdownGame", "ClientUserinfoChanged", "kill"]
    [ ] 2.3.2 - definir funções para cada key's trigger
      [ ] 2.3.2.1 - InitGame: _start_new_game()
      [ ] 2.3.2.2 - ShutdownGame: _close_current_game()
      [ ] 2.3.2.3 - ClientUserinfoChanged: _process_client_info()
      [ ] 2.3.2.4 - Kill: _process_kill()
[ ] 3 - Definir rotas para testes
  [ ] 3.1 - Definir test_parser
[ ] 4 - Definir Services para rotas
