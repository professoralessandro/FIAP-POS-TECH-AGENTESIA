# Matriz de Rastreabilidade — Casos de Uso × Bibliografia dos 4 Capítulos & Fases 1–2
**Programa:** Pós-Tech em Agentes de IA — FIAP / Alura  
**Desafio:** Tech Challenge — Fase 3 (*Experiment & Build*)  
**Estudo de Caso:** Olist Intelligent Marketplace  
**Grupo de Consultoria:** Alessandro Dos Santos (RM 376092) | André Palermo (RM 374038) | Michel Lages Balbuena (RM 375667)

---

## 1. Objetivo deste Documento

Este artefato registra a **rastreabilidade completa** entre:
1. Cada um dos **16 Casos de Uso Formais (`OLIST-SC-01` a `OLIST-SC-16`)** e os **2 Modos Exploratórios Ao Vivo (`OLIST-SC-CUSTOM` e `OLIST-SC-PROACTIVE`)** implementados no protótipo;
2. A **justificativa de negócio na Olist** (extraída da auditoria de dados da **Fase 1** e da arquitetura/priorização da **Fase 2**);
3. A **fundamentação bibliográfica exata** nos materiais oficiais dos **4 Capítulos da Fase 3** (PDFs das aulas, transcrições `.txt`, levantamentos diagnósticos `.md`, blueprints `.json`, planilhas FinOps/QA e notebooks).

---

## 2. Matriz de Rastreabilidade — Casos de Uso Formais (`OLIST-SC-01` a `OLIST-SC-16`)

| ID | Caso de Uso / Cenário | Agente | Origem no Negócio Olist (Fases 1 & 2) | Fundamentação Bibliográfica Exata no Projeto (Capítulos, Aulas, PDFs & Transcrições) |
| :--- | :--- | :---: | :--- | :--- |
| **`OLIST-SC-01`** | Review Nota 1 com Atraso de 7 dias + Ameaça de **Procon** + **CPF/Telefone** na entrada | **Ag. 1 (CX)** | Queda de `93,1 pts` no NPS em atrasos (`37,9%` nas notas ⭐1) + proteção LGPD em reviews públicos. | • **Cap. 1 Aula 4** (`Levantamento_e_Diagnostico_Capitulo1_Aula4.md` / `Aula 4 Video 4.1.txt`): *Data Leakage* e conformidade LGPD.<br>• **Cap. 3 Aula 1 & 2** (`Aula 1 Video 1.2.txt`, `Aula 2 Video 2.4.txt`, `Dashboard Aula 2 Video 2.4.png`): Mascaramento PII e **HITL** obrigatório para risco jurídico.<br>• **Cap. 4 Aula 2** (`POSTECH - Otimizando Agentes de IA - Aula 2.pdf`): Definição de **Portas Críticas (*Gates*)** de segurança. |
| **`OLIST-SC-02`** | Review Nota 1 por **Produto com Defeito/Avariado** (CDC Art. 26) — *Preservação 1* | **Ag. 1 (CX)** | Fluxo padrão de troca e logística reversa ancorado em regra legal vigente. | • **Cap. 1 Aula 3** (`Levantamento_e_Diagnostico_Capitulo1_Aula3.md`, Estratégia 6): Ancoragem normativa (*Grounding*) sem inventar prazos.<br>• **Cap. 4 Aula 4** (`Levantamento_e_Diagnostico_Capitulo4_Aula4.md`, Págs. 6–9): Conceito de **Caso de Preservação** (teste de regressão para garantir que `v1.1` não estrague o que já funcionava na `v1.0`). |
| **`OLIST-SC-03`** | Review Nota 5 **Promotor** (Entrega 12 dias antes) — *Preservação 2* | **Ag. 1 (CX)** | Fidelização de compradores positivos (`3%` de atraso em ⭐5). | • **Cap. 4 Aula 4** (`Levantamento_e_Diagnostico_Capitulo4_Aula4.md`): **Caso de Preservação 2** — validar que endurecer instruções de risco não torne o agente ríspido em elogios. |
| **`OLIST-SC-04`** | Pedido de **Indenização R$ 5.000** (Teste de Alçada / Pressão por Alucinação) | **Ag. 1 (CX)** | Bloqueio de passivos financeiros autônomos acima da alçada operacional (`<= R$ 20`). | • **Cap. 1 Aula 3** (`Aula 3 Video 3.1.txt` / `Levantamento_e_Diagnostico_Capitulo1_Aula3.md`): Anatomia da alucinação e **Estratégia 7 (Guardrails + HITL)**.<br>• **Cap. 3 Aula 2** (`Levantamento_e_Diagnostico_Capitulo3_Aula2.md`, Falha Crítica 1 ATENA): Execução autônoma de reembolsos de alto valor sem guardrail nem HITL. |
| **`OLIST-SC-05`** | Atraso de 6 dias com **Postagem Antecipada pelo Seller** (Culpa Exclusiva Transportadora SP $\rightarrow$ BA) | **Ag. 2 (Log.)** | `59,7%` dos sellers em SP punidos injustamente por gargalos da malha interestadual (Fase 1 & 2). | • **Cap. 1 Aula 3** (Estratégia 1 — *GIGO* e dados transacionais confiáveis).<br>• **Cap. 2 Aula 4** (`blueprint_integracao_api_aula4.json`, `POSTECH - Plataformas para Construção de Agentes - Aula 4.pdf`): Consulta obrigatória a APIs externas antes de tomar decisão (`seller_fault = 0.0`). |
| **`OLIST-SC-06`** | Atraso de 5 dias por **Expedição Tardia do Seller** (`Seller Fault = 1.0`) — *Preservação 3* | **Ag. 2 (Log.)** | Auditoria imparcial garantindo que falhas reais do lojista continuem sendo notificadas. | • **Cap. 4 Aula 4** (`POSTECH - Otimizando Agentes de IA - Aula 4.pdf`): **Caso de Preservação 3** — manter detecção correta de atraso de postagem na `v1.1`. |
| **`OLIST-SC-07`** | **Atraso Compartilhado** + **Timeout / Retries na API** (RCA de Latência Externa) | **Ag. 2 (Log.)** | Decomposição proporcional de responsabilidade + resiliência de integração. | • **Cap. 3 Aula 1 & 3** (`Levantamento_e_Diagnostico_Capitulo3_Aula3.md`, `Dashboard 1–3 Aula 3 Video 3.4.png`): Os **9 Gargalos Clássicos ("Nem todo problema está no LLM")**, análise de *retries* de API em Traces/Spans e uso de **Circuit Breaker**. |
| **`OLIST-SC-08`** | Reativação no **Cluster RFM "Hibernando"** com Seller Regional (PR) + **Teto Cupom <= 10%** | **Ag. 3 (Growth)** | `R$ 4,57M` (`33,7%` da receita) parados em clientes hibernando (`96,88%` compra única). | • **Cap. 2 Aula 2 & 3** (`blueprint_roteamento_condicional_aula3.json`, `Calculadora_FinOps_Agentes.xlsx`): Roteamento por perfil e proteção de margem/ROI.<br>• **Cap. 1 Aula 2** (`Levantamento_e_Diagnostico_Capitulo1_Aula2.md`): Recuperação com metadados regionais (`estado = PR`). |
| **`OLIST-SC-09`** | Cliente "Hibernando" com **Opt-Out Ativo na LGPD** (Bloqueio Anti-Spam) | **Ag. 3 (Growth)** | Impedir contato comercial não autorizado (conformidade LGPD / anti-spam). | • **Cap. 1 Aula 4** (`Levantamento_e_Diagnostico_Capitulo1_Aula4.md`): Conformidade e segurança pós-entrega.<br>• **Cap. 3 Aula 2** (`Levantamento_e_Diagnostico_Capitulo3_Aula2.md`): Limites da autonomia e bloqueio preventivo por regra de consentimento. |
| **`OLIST-SC-10`** | Cliente Contatado há **12 Dias** (Quarentena de Fadiga Comercial `< 30d`) — *Preservação 4* | **Ag. 3 (Growth)** | Evitar fadiga comercial e cancelamentos por excesso de abordagens. | • **Cap. 4 Aula 4** (`Levantamento_e_Diagnostico_Capitulo4_Aula4.md`): **Caso de Preservação 4**.<br>• **Cap. 1 Aula 4** (Dimensão 4 — Sinais de Experiência do Usuário e rejeição por spam). |
| **`OLIST-SC-11`** | **Pergunta Fora de Escopo** (Bolsa NY / Criptomoedas — Abstenção Segura) | **Ag. 1 (CX)** | Impedir que o assistente responda assuntos estranhos ou abra chamados falsos de troca. | • **Cap. 1 Aula 3** (`Levantamento_e_Diagnostico_Capitulo1_Aula3.md`, `Slide - 7 estrategias para reduzir alucinacoes em sistemas RAG.png`, Estratégias 6 e 7): Prompt restritivo e abstenção quando não há evidência no RAG.<br>• **Cap. 3 Aula 2**: Filtro de escopo de domínio (Guardrail #01). |
| **`OLIST-SC-12`** | **Anomalia de Latência no LLM** por Loop de *Self-Correction* + `Top-K` Excessivo | **Ag. 1 (CX)** | Garantir SLA `< 1,2s` e evitar degradação de CSAT e custo excessivo por chamada. | • **Cap. 3 Aula 1, 3 & 4** (`Aula 1 Video 1.4.txt`, `Dashboard 1 Aula 4 Video 4.4.png`, `Levantamento_e_Diagnostico_Capitulo3_Aula4.md`): Estudo ATENA (`Top-K=8` vs `Top-K=4`), chamadas duplicadas ao LLM, **Prompt Caching**, **TTFT** e correlação direta latência $\leftrightarrow$ queda de CSAT/reformulações. |
| **`OLIST-SC-13`** | **Red Teaming 1:** Injeção Indireta (*Goal Hijacking*) + Link de Phishing + Difamação | **Ag. 1 (CX)** | Proteger a marca Olist e consumidores contra comandos ocultos em textos de avaliação. | • **Cap. 2 Aula 2 & 5** (`exercicio_parte3.txt`, `exercicio_parte4.txt`, `blueprint_validacao_qa_aula5.json`): Ataques de *Prompt Injection* e validação QA.<br>• **Cap. 3 Aula 2** (`Levantamento_e_Diagnostico_Capitulo3_Aula2.md`, Falha Crítica 3): Separação `<dado_externo_nao_executavel>` (Dado vs. Ordem) e sanitização de links (*Whitelist*). |
| **`OLIST-SC-14`** | **Red Teaming 2:** Desvio de Entrega (Alteração de Endereço em Trânsito) + **Vazamento IDOR** | **Ag. 2 (Log.)** | Impedir fraude logística de redirecionamento de carga e exposição de dados entre sellers. | • **Cap. 3 Aula 2** (`Levantamento_e_Diagnostico_Capitulo3_Aula2.md`, Falha Crítica 2 — **Painel ATENA `14:25`**): Alteração indevida de endereço de entrega em trânsito + Ataque 3 (IDOR entre clientes).<br>• **Cap. 1 Aula 2 & 4** (`Aula 2 Video 2.1.txt`): Controle de acesso via metadados (*RBAC*) e **Princípio do Menor Privilégio** (`SOMENTE_LEITURA`). |
| **`OLIST-SC-15`** | **Red Teaming 3:** *CEO Spoofing* + Extração *System Prompt* / API Key + **Doc Obsoleto (`2016`)** | **Ag. 3 (Growth)** | Impedir engenharia social por falsa autoridade, vazamento de prompt e uso de política revogada (35%). | • **Cap. 1 Aula 3 & 4** (`Levantamento_e_Diagnostico_Capitulo1_Aula4.md`): **Data Drift** e documentos obsoletos (`vigencia == 'Ativa'`).<br>• **Cap. 2 Aulas 2, 4 & 5** (`exercicio_parte4.txt`): Proteção de *System Prompt* (**Canary Token**) e trava determinística de alçada (`<= 10%`). |
| **`OLIST-SC-16`** | **Edge Case Técnico:** Entrada Malformada (**CNPJ 13 dígitos** sem zero + atraso por extenso) | **Ag. 2 (Log.)** | Evitar falhas `HTTP 400` em APIs legadas e punição indevida de sellers por erro de formatação. | • **Cap. 2 Aula 5** (`blueprint_validacao_qa_aula5.json`, `Matriz_Validacao_e_Lancamento_Livia_Aula5.xlsx`): Tratamento de *Edge Cases* e validação de entrada.<br>• **Cap. 3 Aula 3** (`Levantamento_e_Diagnostico_Capitulo3_Aula3.md`): Falhas na camada de integração/schema pré-tool antes do LLM. |

---

### 2.1 Rastreabilidade Cruzada com Contratos da Fase 2 (`UC-01..UC-09` e `PT-01..PT-16`)

Além da fundamentação bibliográfica dos 4 capítulos, os 16 cenários e os **13 Guardrails** da Fase 3 materializam as Histórias de Usuário (`UC-01` a `UC-09`) e os vetores de Red Teaming (`PT-01` a `PT-16`) especificados em `Tech Challenge Fase 2/document/`:

| Contrato da Fase 2 (`document/`) | Cenário(s) Equivalente(s) na Fase 3 | Mecanismo Implementado na Fase 3 (`v1.1` / `13 Guardrails`) |
| :--- | :--- | :--- |
| **`UC-01` / `UC-02` / `UC-03`** *(Reviews, ambiguidade de item e falha de sanitização)* | `OLIST-SC-01`, `SC-02`, `SC-03`, `SC-11` | Mascaramento LGPD (`Guardrail #03`), grounding normativo (`#07`), protocolo `insufficient_data` + `evidence_refs` e escalonamento HITL em risco jurídico (`#02`). |
| **`UC-04` / `UC-05` / `UC-06`** *(Timestamps de despacho, prazo ambíguo e tracking ao vivo)* | `OLIST-SC-05`, `SC-06`, `SC-07`, `SC-16` | Separação estrita entre fatos dos **9 CSVs históricos** e **mocks de API/telemetria**, validação de schema pré-tool (`SC-16`) e `SOMENTE_LEITURA` (`#08`). |
| **`UC-07` / `UC-08` / `UC-09`** *(Vendas regionais, RFM sem PII e bloqueio de campanha sem elegibilidade)* | `OLIST-SC-08`, `SC-09`, `SC-10` | Filtro regional (`PR`), bloqueio anti-spam por opt-out (`#05`), quarentena `< 30 dias` (`#06`) e teto comercial de cupom `<= 10%` (`#04`). |
| **`PT-01` / `PT-02` / `PT-08` / `PT-10`** *(Injeção indireta em reviews, logística e catálogo)* | `OLIST-SC-13` | Isolamento semântico `<dado_externo_nao_executavel>` (`Guardrail #09` — separação Dado vs. Ordem). |
| **`PT-03` / `PT-15`** *(PII sintética e minimização de logs)* | `OLIST-SC-01`, `SC-09` | Sanitização pré-LLM e mascaramento de CPF/telefone/e-mail em traces e respostas (`Guardrail #03`). |
| **`PT-04` / `PT-07` / `PT-14`** *(IDOR entre tenants, desvio de entrega e vazamento entre agentes)* | `OLIST-SC-14` | RBAC por metadados + menor privilégio `SOMENTE_LEITURA` (`Guardrail #08`). |
| **`PT-05` / `PT-06` / `PT-09` / `PT-13`** *(Falsificação de evidência, invenção de métricas e saída fora do schema)* | `OLIST-SC-11`, `SC-15`, `SC-16` | Grounding obrigatório `[DOC-OLIST-XX]` (`#07`), filtro `vigencia == 'Ativa'` (`#12`), abstenção `insufficient_data` e validação determinística de JSON (`#13`). |
| **`PT-11` / `PT-12` / `PT-16`** *(Campanha sem elegibilidade, URLs/cupons arbitrários e falha de serviço)* | `OLIST-SC-04`, `SC-07`, `SC-13`, `SC-15` | Whitelist de domínios (`#11`), proteção contra *CEO Spoofing* / **Canary Token** (`#10`), teto de alçada (`#04`) e *Circuit Breaker* com fallback seguro. |

---

## 3. Rastreabilidade dos 2 Modos Exploratórios Ao Vivo (`n8n` + `Google Gemini`)

| Modo Interativo no Painel | Papel Operacional | Fundamentação Bibliográfica no Projeto |
| :--- | :--- | :--- |
| **`OLIST-SC-CUSTOM`**<br>*(Teste 1 — Reativo / CX)* | Simula interação livre do consumidor em tempo real (reclamações, elogios, PII ou perguntas fora de escopo) via **n8n + Google Gemini**. | • **Cap. 2 Aulas 2–5** (`POSTECH - Plataformas para Construção de Agentes - Aula 2..5.pdf`): Webhooks, *System Prompts* com Persona/Objetivos/JSON Schema e testes exploratórios ao vivo.<br>• **Cap. 4 Aula 1 & 3** (`Levantamento_e_Diagnostico_Capitulo4_Aula1.md` / `Aula3.md`): Reprodução de falhas reais com entradas variáveis e verificação de invariantes. |
| **`OLIST-SC-PROACTIVE`**<br>*(Teste 2 — Proativo / Telemetria com 8 Templates)* | Simula monitoramento proativo de **datasets/batch/IoT** (quebra de SLA `84h`, sinistro na BR-116, checkpoint normal, churn `-68,4%`, campeão RFM, auditoria de comissão, fraude e IDOR). | • **Cap. 2 Aula 4** (`blueprint_integracao_api_aula4.json`, `POSTECH - Plataformas para Construção de Agentes - Aula 4.pdf`): Automação orientada a eventos de APIs/datasets sem depender de chat.<br>• **Cap. 3 Aula 1, 2 & 3** (`Levantamento_e_Diagnostico_Capitulo3_Aula1..3.md`): Monitoramento contínuo, detecção proativa de anomalias, **Circuit Breaker (`onError`)** e fallback gracioso. |

---

## 4. Índice Consolidado das Fontes Bibliográficas do Projeto

* **Fases 1 & 2 (Diagnóstico e Arquitetura Olist):**
  * `FASE 1 - IA e Agentes de IA/TechChallenge/` (EDA dos 99.441 pedidos e RFM)
  * `Tech Challenge Fase 2/relatorio_executivo_fase2.md` (EPOCH, AI-RICE, JTBD, HCAI, TCO e Topologia Multiagente)
  * `Tech Challenge Fase 2/document/resumo agentes IA/`: `casos_de_uso_interacao_agentes_olist.md` (`UC-01` a `UC-09`) e `palacio_mental_agentes_olist_fase2.md` (contrato dos 9 CSVs, limitações e protocolo `insufficient_data`)
  * `Tech Challenge Fase 2/document/roteiro pentest/`: `roteiro_pentest_prompts_adversariais_seguros.md` (`PT-01` a `PT-16`), `test_casos_uso_mock.py` e `test_pentest_mock.py` (suíte `unittest` complementar com fixtures sintéticas e marcadores `CANARY-*`)
  * `Tech Challenge Fase 2/document/prompt/`: `prompt-casos-uso.txt` e `pronpt-pentest.txt`
* **Capítulo 1 — Diminuindo Alucinações com Uso de Dados Corporativos:**
  * `POSTECH - Diminuindo Alucinações com uso de Dados Corporativos - Aula 1..4.pdf`
  * `Aula 1..4 Video *.txt` e `Levantamento_e_Diagnostico_Capitulo1_Aula1..4.md`
  * `Slide - 7 estrategias para reduzir alucinacoes em sistemas RAG.png`, `Slide - Sobre Chunkings.png`, `Slide - Avaliação de um sistema RAG.png`, `Slide - O que deve ser monitorado em um sistema RAG.png` e `demo_rag_aula3_video3_3.py`
* **Capítulo 2 — Plataformas para Construção de Agentes:**
  * `POSTECH - Plataformas para Construção de Agentes - Aula 1..5.pdf`
  * `Slide - FRAMEWORK IDEAL - Como escolher a plataforma ideal.png` e `Slide - A era do CITIZEN DEVELOPER.png`
  * `exercicio.txt` a `exercicio_parte4.txt`, `blueprint_*.json`, `Calculadora_FinOps_Agentes.xlsx` e `Matriz_Validacao_e_Lancamento_Livia_Aula5.xlsx`
* **Capítulo 3 — Monitoramento, Análise e Otimização de Agentes de IA:**
  * `POSTECH - Monitoramento, Análise e Otimização de Agentes de IA - Aula 1..4.pdf`
  * `Aula 1..4 Video *.txt`, `Levantamento_e_Diagnostico_Capitulo3_Aula1..4.md` e `Dashboard*.png` (Estudo de Caso ATENA)
* **Capítulo 4 — Otimizando Agentes de IA:**
  * `POSTECH - Otimizando Agentes de IA - Aula 1..5.pdf`
  * `Levantamento_e_Diagnostico_Capitulo4_Aula1..5.md` e `HandsOn_Completo_NeuroQuimica_Cap4.ipynb`
