# Imagem customizada do Projeto Olist Intelligent Marketplace (Tech Challenge Fase 3)
# Base oficial n8n com workflow pré-embarcado (sem credenciais/chaves de API)
FROM n8nio/n8n:latest

USER root

# Copia o workflow limpo e o script de inicialização automática
COPY olist_triade_agentes_n8n_workflow.json /workflows/olist_triade_agentes_n8n_workflow.json
COPY custom-entrypoint.sh /custom-entrypoint.sh

# Garante permissão de execução e formato LF no entrypoint (evita erro CRLF no Windows)
RUN sed -i 's/\r$//' /custom-entrypoint.sh && chmod +x /custom-entrypoint.sh

USER node

ENTRYPOINT ["tini", "--", "/custom-entrypoint.sh"]
