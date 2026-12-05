#!/bin/sh
set -e

MARKER_FILE="/home/node/.n8n/.olist_workflow_imported"
WORKFLOW_FILE="/workflows/olist_triade_agentes_n8n_workflow.json"

# Importa o workflow automaticamente apenas na primeira inicialização do volume
if [ ! -f "$MARKER_FILE" ] && [ -f "$WORKFLOW_FILE" ]; then
  echo "[Olist n8n] Primeira inicialização detectada. Importando workflow da Tríade Olist..."
  mkdir -p /home/node/.n8n
  if n8n import:workflow --input="$WORKFLOW_FILE"; then
    touch "$MARKER_FILE"
    echo "[Olist n8n] Workflow importado com sucesso."
  else
    echo "[Olist n8n] Aviso: não foi possível importar automaticamente via CLI; importe manualmente pela UI (/workflows/olist_triade_agentes_n8n_workflow.json)."
  fi
fi

# Inicia o entrypoint oficial do n8n
exec /docker-entrypoint.sh "$@"
