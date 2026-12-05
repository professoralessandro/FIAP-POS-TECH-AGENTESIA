# FIAP Pós-Tech: Engenharia de IA & Agentes Autônomos
## Tech Challenge — Fase 3: Experiment & Build (Construir e Experimentar Agentes Simples)
**Estudo de Caso:** Olist Intelligent Marketplace  
**Data:** Novembro / 2026  

---

### Grupo de Consultoria
* **Alessandro Dos Santos** — RM 376092
* **André Palermo** — RM 374038
* **Michel Lages Balbuena** — RM 375667

---

### 🎯 Escopo e Entregáveis da Fase 3

Esta pasta concentra os artefatos de experimentação, prototipação funcional e validação prática dos agentes desenhados na Fase 2 para a operação da **Olist**:

1. **Evolução do Relatório Executivo (28 páginas):** Continuidade direta do relatório da Fase 2 incorporando implementação prática, contrato de dados (9 CSVs históricos factuais vs. *mocks* de API/telemetria), arquitetura de contexto, testes e resultados da Fase 3 ([relatorio_executivo_fase3.md](relatorio_executivo_fase3.md) e `relatorio_executivo_fase3.pdf`).
2. **Protótipo Funcional de Agente:** Workflow n8n (`olist_triade_agentes_n8n_workflow.json`), motor Python (`prototipo_triade_olist.py`) e Cockpit Interativo (`simulador_interativo_triade_olist.html`) com 16 cenários (`OLIST-SC-01` a `SC-16`) + 2 modos ao vivo no Google Gemini (`TESTE 1 Reativo` e `TESTE 2 Proativo`).
3. **Base de Conhecimento / Contexto Corporativo:** Dados extraídos do dataset Olist (`base_conhecimento_olist/amostra_real_dataset_olist.json`), 8 normas vigentes + 1 norma revogada de 2016 (`politicas_e_regras_negocio_olist.md`) e protocolo anti-alucinação `insufficient_data` / `evidence_refs`.
4. **Avaliação Crítica, Segurança e Rastreabilidade:** Análise experimental `v1.0` vs. `v1.1` (`avaliacao_prototipo/`, `observabilidade_rca/`), 13 Guardrails convergentes com os 16 casos de Pentest (`PT-01` a `PT-16`) e Histórias de Usuário (`UC-01` a `UC-09`) de `../Tech Challenge Fase 2/document/` (mapeados em [matriz_rastreabilidade_casos_bibliografia.md](matriz_rastreabilidade_casos_bibliografia.md)).
5. **Apresentação e Vídeo Executivo (até 5 minutos):** Pitch Deck ([Apresentacao_Executiva_TechChallenge_3.pptx](Apresentacao_Executiva_TechChallenge_3.pptx)) e roteiro de gravação ([roteiro_gravacao_video_e_slides_fase3.md](roteiro_gravacao_video_e_slides_fase3.md)).

