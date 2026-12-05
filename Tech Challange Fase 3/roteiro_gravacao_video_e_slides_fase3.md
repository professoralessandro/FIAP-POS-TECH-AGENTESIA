# Roteiro Executivo de Apresentação e Gravação de Vídeo (Fase 3)
## Estudo de Caso: Olist Intelligent Marketplace — *Experiment & Build*
**Pós-Tech em Agentes de IA — FIAP / Alura**  
**Tempo Limite Obrigatório:** Até 5 minutos (Planejado: **04 minutos e 45 segundos**)  
**Público-Alvo:** Diretoria Executiva da Olist (CEO, COO, VP de CX, CTO)  

---

### Grupo de Consultoria
* **Alessandro Dos Santos** — RM 376092
* **André Palermo** — RM 374038
* **Michel Lages Balbuena** — RM 375667

**Materiais de Apoio na Gravação:**
* 📊 **Deck Executivo:** `Apresentacao_Executiva_TechChallenge_3.pptx` (10 Slides — 16:9)
* ⚙️ **Workflow Ao Vivo (n8n Docker):** `http://localhost:5678` (`olist_triade_agentes_n8n_workflow.json`)
* 🖥️ **Painel Funcional (Cockpit Interativo):** `simulador_interativo_triade_olist.html`

---

## 1. Diretrizes de Gravação e Pacing — Apresentador Único (`04m45s`)

1. **Formato de Apresentação Contínua:** Roteiro estruturado para **apresentador único** conduzindo todo o pitch em nome do grupo de consultoria (Alessandro Dos Santos, André Palermo e Michel Lages Balbuena), com transições fluidas entre slides e demonstração ao vivo.
2. **Estrutura Híbrida (Slides + Demo Ao Vivo):** O edital exige apresentar o protótipo construído, **demonstração do funcionamento**, **exemplos de interação**, **benefícios esperados** e **evolução em relação às fases anteriores**. Antes de iniciar a gravação, deixe o **n8n** e o **Cockpit HTML** abertos em duas abas prontas no navegador para alternar sem cortes.
3. **Cronometragem Segura:** Planejado para **04 minutos e 45 segundos**, garantindo 15 segundos de margem abaixo do limite máximo de 5 minutos.

---

## 2. Roteiro Cronometrado (Slide a Slide + Demo)

### SLIDE 1 & 2 | ABERTURA & EVOLUÇÃO CONTÍNUA (`00:00` – `00:50` | 50s)
* **Em tela:** Slide 1 (Capa) $\rightarrow$ Slide 2 (Arco Evolutivo Fase 1 $\rightarrow$ 2 $\rightarrow$ 3).
* **Fala sugerida:**
  > *"Olá, membros da Diretoria da Olist! Sou [Seu Nome], falando em nome da nossa consultoria em IA Agêntica — formada por Alessandro, André e Michel. Na Fase 1, diagnosticamos quase 100 mil pedidos e expusemos três sangramentos: queda de 93 pontos de NPS em atrasos, punição injusta de sellers de SP na malha interestadual e R$ 4,57 milhões represados em clientes hibernando. Na Fase 2, arquitetamos e aprovamos via AI-RICE, HCAI e TCO a Tríade Integrada de Agentes — CX, Logística e Seller Growth. Hoje, na Fase 3, respondo na prática à pergunta da diretoria: como esses agentes funcionam de fato dentro da operação da Olist?"*

---

### SLIDE 3 | ESCOLHA DA PLATAFORMA (`00:50` – `01:25` | 35s)
* **Em tela:** Slide 3 (`fig6_matriz_selecao_plataformas_fase3.png`).
* **Fala sugerida:**
  > *"Seguindo o Framework Ideal e a Calculadora FinOps do curso, comparamos n8n, Dify, Flowise, Langflow e Make. O n8n venceu com score 9,17 de 10 por unir webhooks reativos e batch, nós determinísticos em JavaScript para aplicar travas LGPD fora da LLM e self-hosting em Docker sem custo por operação proprietária."*

---

### SLIDE 4 & 5 | ARQUITETURA, BASE RAG & ANTI-ALUCINAÇÃO (`01:25` – `02:05` | 40s)
* **Em tela:** Slide 4 (`n8n_Canvas_1.png`) $\rightarrow$ Slide 5 (Base de Conhecimento Olist).
* **Fala sugerida:**
  > *"Aqui vemos o workflow publicado no n8n com 12 nós: o evento entra via Webhook, passa pelo Sanitizador LGPD e pelo Supervisor Router, que aciona o especialista certo — CX, Logística ou Growth. Cada agente possui persona, objetivos, tools mapeadas com menor privilégio e saída JSON estruturada: a LLM tem autonomia cognitiva total para interpretar contexto, nuances e redigir soluções, enquanto os guardrails determinísticos atuam apenas como rede de segurança de alçada e LGPD. E para zerar alucinações, ancoramos os agentes nos 9 CSVs históricos da Olist — mantendo APIs externas como mocks de produção — e em 8 normas corporativas vigentes com filtro contra uma norma revogada de 2016 e protocolo insufficient_data, elevando a fidelidade documental de 51% para 98%."*

---

### SLIDE 6 + DEMO AO VIVO | PAINEL FUNCIONAL GLASS-BOX (`02:05` – `03:20` | 1m15s)
* **Em tela:** Slide 6 rápido (10s) $\rightarrow$ **Alternar para a janela do `simulador_interativo_triade_olist.html`** (e mostrar rapidamente o n8n).
* **Roteiro de Ação na Tela durante a fala:**
  1. Mostrar o seletor com os **16 cenários** + **Comparador `v1.0` vs `v1.1`** (ex.: em `OLIST-SC-01`, mostrar `v1.0` vazando CPF vs `v1.1` mascarando e escalando Procon para HITL).
  2. Selecionar **`TESTE 1: REATIVO / CX`**, digitar/mostrar uma mensagem do cliente (ou pergunta fora de escopo) e clicar em **`Executar no n8n Local`** — apontar o retorno HTTP 200 ao vivo via Google Gemini.
  3. Selecionar **`TESTE 2: PROATIVO / TELEMETRIA`**, escolher um template de dataset (ex.: *Extravio/Sinistro* ou *Risco de Churn*) e mostrar o disparo estruturado + os **13 Guardrails** e a **Cascata de 6 Spans**.
* **Fala sugerida:**
  > *"Para que áreas de negócio e compliance auditem cada decisão sem precisar ler logs brutos, criamos o Painel Funcional Glass-Box. Nele, os 16 casos formais rodam com telemetria determinística para auditoria científica entre v1.0 e v1.1 — vendo na hora o mascaramento de CPF, a citação das normas e o escalonamento humano — enquanto os 2 modos exploratórios disparam o Google Gemini ao vivo no n8n: no Teste 1 Reativo, simulamos entradas livres e inéditas de clientes (CX), e o filtro barra assuntos fora de escopo sem inventar chamados; no Teste 2 Proativo, simulamos eventos editáveis direto dos datasets e telemetria da Olist — como sinistro de carga ou queda de faturamento de seller — acionando o agente especialista com controle humano."*

> 💡 **Cola Técnica para o Apresentador (Racional de Arquitetura — Caso a Banca Pergunte):**
> * **Os 16 Casos Formais (`OLIST-SC-01` a `SC-16`) NÃO chamam a LLM externa:** No n8n, eles percorrem os nós reais de entrada, sanitização LGPD, Supervisor Router e contexto RAG, mas no **Nó 5A** seguem para o **Nó 5B (Spans Determinísticos)**. **Por quê?** Para garantir **reprodutibilidade científica** na comparação `v1.0` vs. `v1.1` (sem variação estocástica entre execuções), latência auditável constante e **custo zero de tokens/cota** durante testes repetitivos de regressão.
> * **Os 2 Modos Genéricos (`TESTE 1` e `TESTE 2`) CHAMAM o Google Gemini real:** No **Nó 5A**, seguem para o **Nó 6A/6B (Google Gemini)** usando a API Key real cadastrada no n8n, provando o funcionamento vivo da IA tanto para textos inéditos de clientes (**Reativo**) quanto para payloads JSON editáveis de datasets (**Proativo**), protegidos por *Circuit Breaker* (`onError`) e fallback no Nó 7 caso a cota gratuita atinja `429`.
> * **Contrato de Fontes & Red Teaming (`Fase 2 ➔ Fase 3`):** Os 9 CSVs históricos são a única fonte factual (não contêm tracking ao vivo, estoque ou opt-out); por isso, as integrações de telemetria/APIs operam como *mocks* controlados, e os cenários `OLIST-SC-13` a `SC-16` + 13 Guardrails materializam os 16 testes de Pentest (`PT-01` a `PT-16`) da Fase 2.

---

### SLIDE 7, 8 & 9 | RESULTADOS: EVALS, RCA, CSAT, HITL & FINOPS (`03:20` – `04:15` | 55s)
* **Em tela:** Slide 7 (`fig2`) $\rightarrow$ Slide 8 (`fig3` + `fig4`) $\rightarrow$ Slide 9 (`fig5` + `Tela 5`).
* **Fala sugerida:**
  > *"Nos números, a evolução foi decisiva: na bateria de 16 cenários — incluindo 4 casos de preservação com zero regressão e 4 ataques de Red Teaming — a aprovação saltou de 25% na v1.0 para 100% na v1.1. A instrumentação em 6 Spans permitiu localizar gargalos de Causa Raiz, como no caso extremo SC-12, onde Circuit Breaker e Prompt Caching derrubaram a latência em 75%, de 4,48 segundos para 1,10 segundo. Em seis semanas monitoradas, o CSAT subiu de 2,1 para 4,8, zeramos as 5 omissões críticas de revisão humana e reduzimos o custo de tokens em 38,3%."*

---

### SLIDE 10 | VISÃO CRÍTICA & RECOMENDAÇÃO FASE 4 (`04:15` – `04:45` | 30s)
* **Em tela:** Slide 10 (Benefícios, Limitações, Dificuldades Reais e Roadmap Fase 4).
* **Fala sugerida:**
  > *"Com transparência executiva, também mapeamos limitações atuais: uso de cota gratuita em API externa — que superamos com fallback resiliente no n8n — base vetorial ainda em memória e contexto de sessão curto. Por isso, recomendamos à diretoria aprovar o avanço para a Fase 4: provisionar chaves corporativas, banco vetorial persistente e integração direta com OMS/transportadoras, mantendo a governança HITL e a esteira contínua de avaliação. Muito obrigado!"*

---

## 3. Checklist Pós-Gravação (Etapa 5)
1. [ ] Exportar o vídeo em `.mp4` (máx. 5 minutos) e subir no repositório/YouTube/Drive com acesso liberado para a banca.
2. [ ] Atualizar o campo `[LINK_VIDEO_FASE3_A_INSERIR_APOS_GRAVACAO]` no topo de `relatorio_executivo_fase3.md`.
3. [ ] Reexecutar `gerar_relatorio_executivo_odt_fase3.py` e converter o PDF final (`relatorio_executivo_fase3.pdf`).
