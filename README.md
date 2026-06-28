# 🎬 CineMatch

> Sistema distribuído para gerenciamento de filmes e séries.

Projeto desenvolvido para a disciplina **C216 - Sistemas Distribuídos** do Instituto Nacional de Telecomunicações (INATEL).

O **CineMatch** permite que usuários cadastrem filmes e séries, criem listas personalizadas, avaliem conteúdos, consultem um ranking dos mais bem avaliados e utilizem um sorteador para descobrir o próximo título a assistir.

---

# 📌 Objetivo

O objetivo deste projeto é aplicar os conceitos estudados durante a disciplina de Sistemas Distribuídos utilizando uma arquitetura em camadas, comunicação entre serviços via HTTP, persistência em banco de dados relacional e execução da aplicação em containers Docker.

---

# 🚀 Funcionalidades

O sistema possui as seguintes funcionalidades:

* Cadastro de filmes e séries
* Edição de mídias
* Exclusão de mídias
* Consulta do catálogo
* Pesquisa por título
* Filtro por gênero
* Filtro por tipo (Filme ou Série)
* Cadastro de avaliações
* Visualização das avaliações de uma mídia
* Criação de listas personalizadas
* Adição de mídias às listas
* Remoção de mídias das listas
* Ranking das mídias mais bem avaliadas
* Sorteador de filme ou série
* Página de estatísticas da aplicação

---

# 🛠 Tecnologias Utilizadas

## Backend

* Python 3.11
* FastAPI
* SQLAlchemy
* Pydantic
* Uvicorn

## Frontend

* Flask
* Jinja2
* HTML5
* CSS3
* Bootstrap

## Banco de Dados

* PostgreSQL

## Testes

* Pytest

## Containers

* Docker
* Docker Compose

---

# 🏗 Arquitetura

A aplicação segue uma arquitetura em camadas (Layered Architecture), separando as responsabilidades de cada módulo para facilitar manutenção, escalabilidade e reutilização do código.

```
                    Usuário
                       │
                       ▼
                Frontend (Flask)
                       │
              Requisições HTTP
                       │
                       ▼
               Backend (FastAPI)
                       │
 ┌─────────────────────┼─────────────────────┐
 │                     │                     │
 ▼                     ▼                     ▼
Controllers        Services          Schemas(Pydantic)
                       │
                       ▼
                 Repositories
                       │
                       ▼
                SQLAlchemy ORM
                       │
                       ▼
                 PostgreSQL
```

## Responsabilidade de cada camada

### Controllers

Responsáveis por receber as requisições HTTP, validar parâmetros e encaminhar as chamadas para os serviços.

---

### Services

Contêm toda a regra de negócio da aplicação.

Exemplos:

* validações
* cálculos
* sorteios
* ranking
* manipulação de listas

---

### Repositories

Realizam toda comunicação com o banco de dados utilizando SQLAlchemy.

Nenhuma consulta SQL fica dentro dos Controllers.

---

### Models

Representam as tabelas do banco de dados.

---

### Schemas

Utilizados pelo FastAPI/Pydantic para validação dos dados enviados e recebidos pela API.

---

# 📂 Estrutura do Projeto

```
cinematch
│
├── backend
│   ├── controllers
│   ├── services
│   ├── repositories
│   ├── models
│   ├── schemas
│   ├── database
│   ├── tests
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
│
├── frontend
│   ├── static
│   ├── templates
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
│
├── database
│   └── init.sql
│
├── docker-compose.yml
│
└── README.md
```

---

# 🗄 Modelagem do Banco

O banco foi modelado utilizando PostgreSQL.

## Usuario

Armazena os usuários cadastrados.

| Campo | Tipo    |
| ----- | ------- |
| id    | Integer |
| nome  | String  |
| email | String  |
| senha | String  |

---

## Midia

Representa filmes e séries.

| Campo   | Tipo           |
| ------- | -------------- |
| id      | Integer        |
| titulo  | String         |
| tipo    | Filme ou Série |
| genero  | String         |
| ano     | Integer        |
| sinopse | Text           |

---

## Avaliacao

Armazena avaliações realizadas pelos usuários.

| Campo      | Tipo    |
| ---------- | ------- |
| id         | Integer |
| nota       | Float   |
| comentario | Text    |
| usuario_id | FK      |
| midia_id   | FK      |

Relacionamento:

```
Usuario (1)

↓

Avaliação (N)

↑

Midia (1)
```

---

## Lista

Lista personalizada criada por um usuário.

Exemplos:

* Favoritos
* Assistir Depois
* Maratona Marvel

---

## ListaMidia

Tabela intermediária responsável pela relação muitos para muitos.

```
Lista

N

↓

ListaMidia

↑

N

Midia
```

---

# 📡 API REST

## Mídias

| Método | Endpoint     | Descrição             |
| ------ | ------------ | --------------------- |
| GET    | /midias      | Lista todas as mídias |
| GET    | /midias/{id} | Busca uma mídia       |
| POST   | /midias      | Cadastra uma mídia    |
| PUT    | /midias/{id} | Atualiza uma mídia    |
| DELETE | /midias/{id} | Remove uma mídia      |

---

## Avaliações

| Método | Endpoint               |
| ------ | ---------------------- |
| POST   | /avaliacoes            |
| GET    | /avaliacoes/midia/{id} |

---

## Listas

| Método | Endpoint                       |
| ------ | ------------------------------ |
| GET    | /listas                        |
| POST   | /listas                        |
| GET    | /listas/{id}                   |
| POST   | /listas/{id}/midias            |
| DELETE | /listas/{id}/midias/{midia_id} |

---

## Ranking

| Método | Endpoint |
| ------ | -------- |
| GET    | /ranking |

Retorna as mídias ordenadas pela média das avaliações.

---

## Sorteador

| Método | Endpoint |
| ------ | -------- |
| GET    | /sortear |

Realiza o sorteio aleatório de uma mídia.

Filtros opcionais:

```
/sortear?tipo=FILME

/sortear?tipo=SERIE

/sortear?genero=Ação
```

---

## Estatísticas

| Método | Endpoint      |
| ------ | ------------- |
| GET    | /estatisticas |

Retorna:

* quantidade de filmes
* quantidade de séries
* quantidade de listas
* quantidade de avaliações

---

# 💻 Executando o Projeto

## Pré-requisitos

* Docker Desktop
* Docker Compose

---

## Clonar o projeto

```bash
git clone https://github.com/SEU_USUARIO/cinematch.git
```

```bash
cd cinematch
```

---

## Construir as imagens

```bash
docker compose build
```

ou

```bash
docker compose build --no-cache
```

---

## Iniciar a aplicação

```bash
docker compose up
```

ou

```bash
docker compose up --build
```

---

## Executar em segundo plano

```bash
docker compose up -d
```

---

## Visualizar logs

```bash
docker compose logs
```

Logs de um serviço específico:

```bash
docker compose logs backend
```

```bash
docker compose logs frontend
```

```bash
docker compose logs postgres
```

---

## Parar a aplicação

```bash
docker compose down
```

---

## Remover volumes

```bash
docker compose down -v
```

---

## Reconstruir completamente

```bash
docker compose down

docker compose build --no-cache

docker compose up
```

---

# 🧪 Executando os Testes

Entrar no container do backend:

```bash
docker exec -it cinematch-backend bash
```

Executar os testes:

```bash
pytest
```

ou

```bash
pytest tests/
```

---

# 🌐 Acessando a Aplicação

Frontend

```
http://localhost:5000
```

Backend

```
http://localhost:8000
```

Documentação Swagger

```
http://localhost:8000/docs
```

---

# 🔄 Fluxo da Aplicação

```
Usuário

↓

Frontend (Flask)

↓

Requisição HTTP

↓

FastAPI

↓

Controller

↓

Service

↓

Repository

↓

PostgreSQL

↓

Resposta

↓

Frontend

↓

Usuário
```

---

# 🧪 Boas Práticas Utilizadas

* Arquitetura em camadas
* Repository Pattern
* Service Layer
* Separação de responsabilidades
* SQLAlchemy ORM
* Validação com Pydantic
* API RESTful
* Docker Compose
* Organização modular
* Código reutilizável
* Testes automatizados com Pytest

---

# 📈 Melhorias Futuras

* Sistema de autenticação com JWT
* Login de usuários
* Upload de capas dos filmes
* Consumo da API TMDB
* Recomendações baseadas em avaliações
* Favoritos
* Histórico de visualizações
* Compartilhamento de listas
* Busca por atores e diretores
* Paginação da API
* Cache com Redis
* CI/CD com GitHub Actions

---

# 👨‍💻 Autor
Desenvolvido por:

**Karolina Oliveira da Silva**

Projeto desenvolvido para a disciplina **C216 – Sistemas Distribuídos** do **Instituto Nacional de Telecomunicações (INATEL)**, com o objetivo de aplicar conceitos de arquitetura distribuída, desenvolvimento de APIs REST, persistência de dados, testes automatizados e conteinerização utilizando Docker.
