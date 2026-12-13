# Arquitetura Técnica — io_conscios

> **Versão:** `1.0.0` | **Stack Principal:** `Python`

## 1. Visão Topológica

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

## 2. Responsabilidade dos Módulos

### `core/`
- **Arquivos mapeados:** 12
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `core`

### `db/`
- **Arquivos mapeados:** 3
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `db`

### `docs/`
- **Arquivos mapeados:** 2
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `docs`

### `routers/`
- **Arquivos mapeados:** 2
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `routers`

### `tests/`
- **Arquivos mapeados:** 2
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `tests`

## 3. Superfícies de Integração

- **Rotas HTTP mapeadas:** 11
- **Subcomandos CLI mapeados:** 0
- **Variáveis de ambiente detectadas:** 6

*Mantido pelo Agente CLIO (`Pantheon IO · penta-spec-cli`).*
