# Testes E2E Playwright & Vídeos Auxiliares (`Simulador Olist + n8n`)

Esta suíte automatizada com **Playwright** executa testes reais ponta a ponta fora do Antigravity (abrindo o **Simulador Glass-Box** e o histórico **Executions do n8n** em sessões Chromium), validando retorno `HTTP 200`, JSON válido, mascaramento LGPD e gravando **3 vídeos auxiliares separados** para apoio à apresentação executiva.

## Vídeos Gerados (`videos/`)
1. `01_auditoria_v1_vs_v11_e_benchmark.webm` — Comparação `v1.0` vs. `v1.1` em `OLIST-SC-01`, disparo no n8n, `OLIST-SC-13` (Red Teaming) + histórico no n8n.
2. `02_teste1_reativo_gemini_ao_vivo.webm` — `TESTE 1: REATIVO / CX` no Google Gemini ao vivo (reclamação com CPF + pergunta fora de escopo) + histórico no n8n.
3. `03_teste2_proativo_telemetria_ao_vivo.webm` — `TESTE 2: PROATIVO / TELEMETRIA` (template de sinistro/extravio) + histórico no n8n.

*(Se o `ffmpeg` estiver instalado no PATH, cada `.webm` também é convertido automaticamente para `.mp4`.)*

## Como Executar

1. Garanta que o **n8n** esteja rodando em `http://localhost:5678` com o workflow publicado (**Active / Publish**).
   - O script usa automaticamente `http://localhost:8080` se o `docker-compose` do simulador estiver ativo, ou faz fallback para `../simulador_interativo_triade_olist.html`.
2. **(Apenas na primeira vez)** Salve a sessão autenticada do n8n localmente (o arquivo `.n8n_auth_state.json` fica fora do Git):
   ```bash
   python test_e2e_simulador_n8n.py --setup-login
   ```
3. **Rode os testes e grave os 3 vídeos:**
   ```bash
   python test_e2e_simulador_n8n.py
   ```
4. Para gravar apenas um cenário específico (útil para economizar cota do Gemini):
   ```bash
   python test_e2e_simulador_n8n.py --cenario 02
   ```
