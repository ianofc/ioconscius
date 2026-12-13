# io_conscios

> *Integrante do ecossistema **MultiVerso IO · IO Santos Group** — documentação técnica mantida pelo **Agente CLIO** (`Pantheon IO · penta-spec-cli`).*

<div align="center">

**USER["Usuário / Cliente / API"]**

![Version](https://img.shields.io/badge/version-1.0.0-4f46e5)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Tested-0A9EDC?logo=pytest&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![CLIO](https://img.shields.io/badge/CLIO_Docs-Pantheon_IO-059669)

</div>

---

## 📖 Sumário

- [Visão Geral](#-visão-geral)
- [Arquitetura & Fluxo](#-arquitetura--fluxo)
- [Stack & Tecnologias Reais](#-stack--tecnologias-reais)
- [Estrutura de Pastas](#-estrutura-de-pastas)
- [Endpoints HTTP Detectados](#-endpoints-http-detectados)
- [Variáveis de Ambiente](#-variáveis-de-ambiente)
- [Documentação Completa (`docs/`)](#-documentação-completa-docs)
- [Como Executar Localmente](#-como-executar-localmente)
- [Testes & Qualidade](#-testes--qualidade)

---

## 🌟 Visão Geral

USER["Usuário / Cliente / API"]

| Dimensão | Estado Mapeado no Repositório |
| :--- | :--- |
| **Stack Principal** | `Python` |
| **Versão** | `1.0.0` |
| **Base de Código** | `19` arquivo(s)-fonte · `2` arquivo(s) de teste |
| **Containerização** | Docker Compose + Dockerfiles disponíveis |
| **Endpoints / Scripts** | `11` rota(s) HTTP · `0` script(s) · `0` comando(s) CLI |

---

## 🏗️ Arquitetura & Fluxo

```mermaid
flowchart TB
    USER["Usuário / Cliente / API"]
    subgraph CORE["io_conscios (Python)"]
        core["core (12 arq.)"]
        db["db (3 arq.)"]
        routers["routers (2 arq.)"]
    end
    USER --> core
    core --> db
    db --> routers
    subgraph INFRA["Dados, Mensageria & IA"]
        PG["PostgreSQL / pgvector"]
    end
    routers -.-> PG
```

---

## 🛠️ Stack & Tecnologias Reais

| Categoria / Tecnologia | Status no Repositório |
| :--- | :--- |
| **Django** | Detectado nos manifestos e código-fonte real |
| **Docker** | Detectado nos manifestos e código-fonte real |
| **FastAPI** | Detectado nos manifestos e código-fonte real |
| **PostgreSQL** | Detectado nos manifestos e código-fonte real |
| **Pydantic** | Detectado nos manifestos e código-fonte real |
| **Pytest** | Detectado nos manifestos e código-fonte real |
| **Python** | Detectado nos manifestos e código-fonte real |

---

## 📁 Estrutura de Pastas

| Módulo | Caminho | Arquivos | Docker | Papel Identificado |
| :--- | :--- | :---: | :---: | :--- |
| **core** | `core/` | 12 | Não | Módulo `core` |
| **db** | `db/` | 3 | Não | Módulo `db` |
| **docs** | `docs/` | 2 | Não | Módulo `docs` |
| **routers** | `routers/` | 2 | Não | Módulo `routers` |
| **tests** | `tests/` | 2 | Não | Módulo `tests` |

```text
io_conscios/
├── core/
│   ├── __init__.py
│   ├── agents.py
│   ├── auth.py
│   ├── behavior.py
│   ├── brain.py
│   ├── config.py
│   ├── legacy.py
│   ├── logger.py
│   ├── models.py
│   ├── proactive.py
│   ├── safety.py
│   └── validators.py
├── db/
│   ├── __init__.py
│   ├── database.py
│   └── tables.py
├── docs/
│   ├── ARCHITECTURE.md
│   └── CONTRIBUTING.md
├── routers/
│   ├── chat.py
│   └── education.py
├── tests/
│   ├── __init__.py
│   └── test_core.py
├── .env
├── conscios_brain.db
├── docker-compose.yml
├── Dockerfile
├── main.py
├── README.md
├── requirements.txt
└── run_local.py
```

---

## 🔌 Endpoints HTTP Detectados

| Método | Rota | Arquivo |
| :---: | :--- | :--- |
| `GET` | `/` | `main.py` |
| `POST` | `/v1/judge/action` | `main.py` |
| `POST` | `/v1/feed/strategy` | `main.py` |
| `POST` | `/v1/proactive/suggest` | `main.py` |
| `POST` | `/v1/legacy/consult` | `main.py` |
| `POST` | `/v1/chat/simple_interact` | `main.py` |
| `POST` | `/interact` | `routers/chat.py` |
| `POST` | `/exam` | `routers/education.py` |
| `POST` | `/lesson_plan` | `routers/education.py` |
| `POST` | `/activity` | `routers/education.py` |
| `POST` | `/analyze_student` | `routers/education.py` |

---

## 🔐 Variáveis de Ambiente

Configure estas variáveis em um arquivo `.env` local (nunca versione segredos no Git):

```env
APP_ENV=
DATABASE_URL=
GEMINI_API_KEY=
LOG_LEVEL=
PORT=
SERVICE_TOKEN_SECRET=
```

---

## 📚 Documentação Completa (`docs/`)

| Guia | Descrição |
| :--- | :--- |
| [**docs/ARCHITECTURE.md**](docs/ARCHITECTURE.md) | Topologia do sistema, diagrama Mermaid, responsabilidades dos módulos e superfícies de integração. |
| [**docs/CONTRIBUTING.md**](docs/CONTRIBUTING.md) | Fluxo de contribuição, padrões de commit e checklist de validação Zero-Trust. |

---

## 💻 Como Executar Localmente

### Python

```bash
# 1. Crie e ative o ambiente virtual
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1 | Linux/macOS: source .venv/bin/activate

# 2. Instale as dependências
pip install -r requirements.txt  # ou pip install -e .
```

### Com Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

---

## ✅ Testes & Qualidade

```bash
python -m pytest -v
penta-spec doctor -p .
```

---

<div align="center">
Desenvolvido por <b>IO Santos Group / MultiVerso IO</b> · Documentado pelo <b>Agente CLIO (Pantheon IO)</b> em 2026-12-13 23:16 UTC
</div>
