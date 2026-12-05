# Ambiente Docker Replicável — Tríade de Agentes Olist (`n8n` + Cockpit Simulador)

Esta pasta reúne **apenas os arquivos necessários** para que qualquer integrante do grupo suba localmente, com um único comando Docker, o servidor **n8n** já com o workflow da Tríade Olist pré-embarcado + o **Painel Funcional / Simulador HTML** em `http://localhost:8080`.

> **Segurança:** Nenhuma chave de API ou banco SQLite pessoal é versionado neste repositório. Cada integrante utiliza sua própria chave gratuita do Google AI Studio.

---

## Conteúdo desta Pasta

* `Dockerfile`: Constrói a imagem `olist-triade-n8n:latest` baseada em `n8nio/n8n:latest` com o workflow `/workflows/olist_triade_agentes_n8n_workflow.json` pré-embarcado.
* `custom-entrypoint.sh`: Importa o workflow automaticamente na primeira subida do volume `olist_n8n_data`.
* `docker-compose.yml`: Orquestra o container `n8n-olist-triade` (`localhost:5678`) e o servidor web leve `olist-simulador-cockpit` (`localhost:8080`).
* `.env.example`: Modelo de variáveis para apontar para uma imagem publicada no Docker Hub, se desejar.
* `olist_triade_agentes_n8n_workflow.json`: Workflow funcional da Tríade Olist (12 nós).
* `simulador_interativo_triade_olist.html`: Cockpit Glass-Box com os 16 cenários de benchmark + `TESTE 1` (Reativo) e `TESTE 2` (Proativo).

---

## 1. Como os Integrantes do Grupo Sobem na Máquina Local

### Pré-requisitos
* **Docker Desktop** instalado e em execução.
* Uma chave gratuita de API do **Google AI Studio** (`https://aistudio.google.com/apikey`).

### Passo a Passo (3 minutos)

1. **Entre nesta pasta pelo terminal:**
   ```bash
   cd "Tech Challange Fase 3/ambiente_docker_n8n"
   ```

2. **Suba toda a infraestrutura (n8n + Simulador Web):**
   * Se já tiver a imagem no Docker Hub configurada em `.env`:
     ```bash
     docker compose up -d
     ```
   * Ou construindo localmente a partir do `Dockerfile` (funciona sem depender de Docker Hub):
     ```bash
     docker compose up -d --build
     ```

3. **Configure sua API Key do Gemini no n8n:**
   * Acesse `http://localhost:5678` e crie seu usuário local do n8n.
   * Abra o workflow **`Olist — Tríade de Agentes (CX, Logística & Growth)`** (já importado automaticamente).
   * Clique no nó **`6B. Google Gemini Chat Model`**, crie/selecione a credencial **Google Gemini(PaLM) Api** e cole sua API Key do Google AI Studio.
   * Salve e clique em **Active / Publish** no canto superior direito para liberar o webhook de produção (`/webhook/olist-triad-orchestrator`).

4. **Abra o Simulador / Cockpit:**
   * Acesse **`http://localhost:8080`** no navegador (ou abra `simulador_interativo_triade_olist.html` diretamente).
   * Verifique se o campo de URL do webhook aponta para `http://localhost:5678/webhook/olist-triad-orchestrator` e teste os 16 casos + **`TESTE 1: REATIVO / CX`** + **`TESTE 2: PROATIVO / TELEMETRIA`**.

---

## 2. Como Publicar/Atualizar a Imagem no Docker Hub (`andrepalermo`)

Depois de fazer login no Docker Hub (`docker login`), execute a partir desta pasta:

```bash
docker build -t andrepalermo/olist-triade-n8n:latest .
docker push andrepalermo/olist-triade-n8n:latest
```

O `docker-compose.yml` já está configurado por padrão com `andrepalermo/olist-triade-n8n:latest`, permitindo que qualquer colega baixe a imagem pronta do Docker Hub com um simples `docker compose up -d`.
