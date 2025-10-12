# Quake Parser API (FastAPI)

Projeto: parser de `games.log` do Quake 3 + API com FastAPI.

## Objetivo

- Ler e agrupar dados de cada jogo do arquivo `games.log`.
- Para cada jogo gerar `total_kills`, `players` e `kills` por jogador.
- Disponibilizar uma API para consultar jogos por ID e ranking geral.

## Tecnologias e Arquitetura

Este projeto foi implementado usando **Python 3.13.2** e **FastAPI 0.119.0**, seguindo uma arquitetura limpa, modular e orientada a objetos.
O projeto também dispõe da imagem **Docker** permitindo a execução ágil e controlada via **compose**.

### Principais Tecnologias

- **FastAPI**: Framework moderno e de alta performance para construção de APIs.
- **Pydantic**: Para validação e serialização de dados das respostas da API (`schemas.py`).
- **Python OOP**: Classes principais (`Game`, `Parser`) encapsulam a lógica do domínio.
- **Pattern de Repositórios**: `GameRepository` abstrai o acesso a dados e a lógica de parsing, permitindo fácil migração futura para banco de dados.
- **Pattern de Services**: `GameService` centraliza a lógica de negócio, desacoplando os endpoints da API do acesso a dados.
- **Rotas Modulares**: Endpoints organizados em `routes/`, facilitando escalabilidade e manutenção.
- **Configurações Centrais**: `core.py` centraliza paths e configurações, facilitando alterações no ambiente.

### Possíveis Melhorias Futuras

Graças à arquitetura atual, é possível:
- **Integração com Banco de Dados**: Os repositórios podem ser facilmente estendidos para buscar/armazenar os jogos em um banco de dados em vez de ler do log.
- **Cache**: A camada de serviços pode implementar cache para rankings ou consultas frequentes.
- **Análises Avançadas**: Adicionar endpoints para estatísticas adicionais ou filtros por mapa, arma ou jogador é simples.
- **Testes Automatizados**: A separação entre parser, repositório e services facilita a criação de testes unitários.

## Executando o App

- Para executar o teste: 
	### Docker: docker-compose up --build
		- Servidor em: http://localhost/8000/
			- http://localhost/8000/health/  :  Para verificar estabilidade da API
			- http://localhost/8000/games/  :  Para solicitar todos os GAMES do LOG
			- http://localhost/8000/games/{id}  :  Para solicitar GAMES via id
			- http://localhost/8000/reload/  :  Para solicitar o PARSE execute o LOG novamente
			- http://localhost/8000/ranking/  :  Para solicitar RANKING de todos os GAMES
			- http://localhost/8000/ranking/{id}  :  Para solicitar RANKING de GAMES via id
			- http://localhost/8000/preview  :  Para verificar leitura linha a linha do LOG nas primeiras 50 linhas
			- http://localhost/8000/preview/lines={num}  :  Para verificar leitura linha a linha do LOG nas primeiras num linhas


	### Local: 

		- python -m venv venv
		- source venv/bin/activate
		- pip install -r requirements.txt
		- uvicorn app.main:app --reload
		- Servidor em: http://127.0.0.1:8000 
		- http://127.0.0.1:8000/health/         : Para verificar estabilidade da API
		- http://127.0.0.1:8000/games/          : Para solicitar todos os GAMES do LOG
		- http://127.0.0.1:8000/games/{id}      : Para solicitar GAMES via id
		- http://127.0.0.1:8000/games/reload/   : Para solicitar o PARSE execute o LOG novamente
		- http://127.0.0.1:8000/ranking/        : Para solicitar RANKING de todos os GAMES
		- http://127.0.0.1:8000/ranking/{id}    : Para solicitar RANKING de GAMES via id
		- http://127.0.0.1:8000/preview         : Para verificar leitura linha a linha do LOG nas primeiras 50 linhas
		- http://127.0.0.1:8000/preview/{num}   : Para verificar leitura linha a linha do LOG nas primeiras num linhas

