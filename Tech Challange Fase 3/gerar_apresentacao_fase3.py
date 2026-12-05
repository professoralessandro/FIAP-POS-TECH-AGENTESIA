# -*- coding: utf-8 -*-
"""
Script: gerar_apresentacao_fase3.py
Objetivo: Gerar Apresentacao_Executiva_TechChallenge_3.pptx (16:9 Widescreen, 10 Slides Executivos)
Padrão Visual: Cabeçalho Institucional Oficial FIAP + Alura + POS TECH em TODOS os slides
Case: Olist Intelligent Marketplace — Tech Challenge Fase 3 (Experiment & Build)
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
OUT_PPTX = os.path.join(BASE_DIR, "Apresentacao_Executiva_TechChallenge_3.pptx")

# Paleta Executiva Consistente com Gráficos, Cockpit e Fase 2
BG_DARK = RGBColor(13, 19, 31)       # #0D131F
BG_CARD = RGBColor(20, 29, 46)       # #141D2E
BORDER_C = RGBColor(45, 55, 72)      # #2D3748
C_WHITE = RGBColor(249, 250, 251)    # #F9FAFB
C_SUB = RGBColor(209, 213, 219)      # #D1D5DB
C_MUTED = RGBColor(156, 163, 175)    # #9CA3AF
C_BLUE = RGBColor(59, 130, 246)      # #3B82F6
C_CYAN = RGBColor(6, 182, 212)       # #06B6D4
C_GREEN = RGBColor(16, 185, 129)     # #10B981
C_AMBER = RGBColor(245, 158, 11)     # #F59E0B
C_PURPLE = RGBColor(139, 92, 246)    # #8B5CF6
C_RED = RGBColor(239, 68, 68)        # #EF4444


def set_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_institutional_header(slide):
    """Cabeçalho padrão FIAP + Alura + POS TECH idêntico ao da Fase 2, atualizado para Fase 3."""
    logo_postech = os.path.join(ASSETS_DIR, "logo_postech.png")
    logo_fiap = os.path.join(ASSETS_DIR, "logo_fiap_alura.png")

    if os.path.exists(logo_postech):
        slide.shapes.add_picture(logo_postech, Inches(0.45), Inches(0.14), width=Inches(2.35), height=Inches(0.37))

    if os.path.exists(logo_fiap):
        slide.shapes.add_picture(logo_fiap, Inches(10.35), Inches(0.14), width=Inches(2.53), height=Inches(0.41))

    # Bloco central: Agentes de IA / Tech Challenge — Fase 3
    tb_c = slide.shapes.add_textbox(Inches(4.35), Inches(0.10), Inches(4.63), Inches(0.62))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True

    p1 = tf_c.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "Agentes de IA"
    r1.font.name = "Arial"
    r1.font.size = Pt(13)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf_c.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = "Tech Challenge — Fase 3"
    r2.font.name = "Arial"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = C_MUTED

    # Linha divisória sutil abaixo do cabeçalho institucional
    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(0.76), Inches(12.43), Inches(0.015))
    sep.fill.solid()
    sep.fill.fore_color.rgb = BORDER_C
    sep.line.fill.background()


def add_header(slide, tag, title, subtitle=""):
    add_institutional_header(slide)

    tb_tag = slide.shapes.add_textbox(Inches(0.55), Inches(0.84), Inches(9.0), Inches(0.26))
    p_tag = tb_tag.text_frame.paragraphs[0]
    r_tag = p_tag.add_run()
    r_tag.text = tag.upper()
    r_tag.font.name = "Arial"
    r_tag.font.size = Pt(9.5)
    r_tag.font.bold = True
    r_tag.font.color.rgb = C_CYAN

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(1.06), Inches(12.23), Inches(0.44))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.name = "Arial"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    if subtitle:
        tb_sub = slide.shapes.add_textbox(Inches(0.55), Inches(1.48), Inches(12.23), Inches(0.28))
        p_sub = tb_sub.text_frame.paragraphs[0]
        r_sub = p_sub.add_run()
        r_sub.text = subtitle
        r_sub.font.name = "Arial"
        r_sub.font.size = Pt(11)
        r_sub.font.color.rgb = C_MUTED


def add_footer(slide, num, total=10):
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(7.14), Inches(10.0), Inches(0.25))
    p = tb.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = "FIAP Pós-Tech em Agentes de IA  |  Consultoria Olist Intelligent Marketplace — Tech Challenge Fase 3"
    r.font.name = "Arial"
    r.font.size = Pt(9)
    r.font.color.rgb = C_MUTED

    tb_n = slide.shapes.add_textbox(Inches(11.5), Inches(7.14), Inches(1.28), Inches(0.25))
    p_n = tb_n.text_frame.paragraphs[0]
    p_n.alignment = PP_ALIGN.RIGHT
    r_n = p_n.add_run()
    r_n.text = f"{num} / {total}"
    r_n.font.name = "Arial"
    r_n.font.size = Pt(9.5)
    r_n.font.bold = True
    r_n.font.color.rgb = C_CYAN


def add_card(slide, x, y, w, h, title, bullets, accent=C_BLUE, title_size=12.5, body_size=10):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = BG_CARD
    card.line.color.rgb = accent
    card.line.width = Pt(1.5)

    tb = slide.shapes.add_textbox(Inches(x + 0.16), Inches(y + 0.10), Inches(w - 0.32), Inches(h - 0.20))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = title
    r0.font.name = "Arial"
    r0.font.size = Pt(title_size)
    r0.font.bold = True
    r0.font.color.rgb = accent
    p0.space_after = Pt(5)

    for b in bullets:
        p = tf.add_paragraph()
        r = p.add_run()
        r.text = b
        r.font.name = "Arial"
        r.font.size = Pt(body_size)
        r.font.color.rgb = C_SUB
        p.space_after = Pt(3.5)


def add_image_fit(slide, img_name, x, y, max_w, max_h):
    path = os.path.join(ASSETS_DIR, img_name)
    if not os.path.exists(path):
        print(f"AVISO: imagem não encontrada: {path}")
        return
    with Image.open(path) as im:
        w_px, h_px = im.size
    ratio = w_px / h_px
    w = max_w
    h = w / ratio
    if h > max_h:
        h = max_h
        w = h * ratio
    x_centered = x + (max_w - w) / 2
    y_centered = y + (max_h - h) / 2
    slide.shapes.add_picture(path, Inches(x_centered), Inches(y_centered), width=Inches(w), height=Inches(h))


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==========================================================================
    # SLIDE 1: CAPA EXECUTIVA (COM CABEÇALHO OFICIAL FIAP + ALURA + POS TECH)
    # ==========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1)
    add_institutional_header(s1)

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.30), Inches(4.5), Inches(0.40))
    badge.adjustments[0] = 0.2
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(16, 42, 67)
    badge.line.color.rgb = C_CYAN
    p_b = badge.text_frame.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    r_b = p_b.add_run()
    r_b.text = "EXPERIMENT & BUILD — PROTOTIPAÇÃO FUNCIONAL"
    r_b.font.name = "Arial"
    r_b.font.size = Pt(10.5)
    r_b.font.bold = True
    r_b.font.color.rgb = C_CYAN

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.95), Inches(11.7), Inches(1.55))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    r1 = p1.add_run()
    r1.text = "Olist Intelligent Marketplace"
    r1.font.name = "Arial"
    r1.font.size = Pt(40)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf1.add_paragraph()
    r2 = p2.add_run()
    r2.text = "Protótipo Funcional da Tríade Integrada de Agentes de IA"
    r2.font.name = "Arial"
    r2.font.size = Pt(21)
    r2.font.bold = True
    r2.font.color.rgb = C_GREEN

    tb_sub = s1.shapes.add_textbox(Inches(0.8), Inches(3.75), Inches(11.5), Inches(0.85))
    tf_sub = tb_sub.text_frame
    tf_sub.word_wrap = True
    ps = tf_sub.paragraphs[0]
    rs = ps.add_run()
    rs.text = "Respondendo à Diretoria Executiva: “Como os agentes de IA funcionariam na prática dentro da operação da Olist?”"
    rs.font.name = "Arial"
    rs.font.size = Pt(15)
    rs.font.color.rgb = C_SUB

    add_card(s1, 0.8, 4.95, 7.2, 1.75, "Consultoria Estratégica em IA Agêntica", [
        "• Alessandro Dos Santos — RM 376092",
        "• André Palermo — RM 374038",
        "• Michel Lages Balbuena — RM 375667"
    ], accent=C_BLUE, title_size=13, body_size=12)

    add_card(s1, 8.3, 4.95, 4.2, 1.75, "Stack Validada na Fase 3", [
        "• Orquestração: n8n Docker + Webhooks",
        "• LLM Real: Google Gemini + Circuit Breaker",
        "• Auditoria: Cockpit Glass-Box & 16 Evals"
    ], accent=C_GREEN, title_size=13, body_size=11)
    add_footer(s1, 1)

    # ==========================================================================
    # SLIDE 2: CONTINUIDADE EVOLUTIVA (FASE 1 -> FASE 2 -> FASE 3)
    # ==========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_header(s2, "Continuidade do Programa Corporativo de IA",
               "Evolução Contínua: Do Diagnóstico à Experimentação Funcional",
               "Reutilização e expansão rigorosa dos entregáveis das Fases 1 e 2 para validação operacional na Fase 3")

    add_card(s2, 0.55, 1.90, 3.85, 3.25, "FASE 1 — Diagnóstico (Concluída)", [
        "• Auditoria de 99.441 pedidos Olist (9 tabelas)",
        "• Queda de 93,1 pts no NPS em atrasos",
        "• 59,7% dos sellers em SP penalizados injustamente por frete interestadual",
        "• R$ 4,57M (33,7% da receita) represados no cluster RFM Hibernando",
        "• 96,88% dos clientes sem recompra"
    ], accent=C_BLUE, body_size=10.3)

    add_card(s2, 4.74, 1.90, 3.85, 3.25, "FASE 2 — Arquitetura (Concluída)", [
        "• Priorização EPOCH, Matriz 3D & AI-RICE",
        "• Tríade Integrada Aprovada:",
        "   1. Agente CX & Reviews (864 pts)",
        "   2. Agente Logística & SLA (400 pts)",
        "   3. Agente Seller Growth (375 pts)",
        "• HCAI + TCO 12 meses (Break-Even Mês 4)"
    ], accent=C_CYAN, body_size=10.3)

    add_card(s2, 8.93, 1.90, 3.85, 3.25, "FASE 3 — Experiment & Build (Atual)", [
        "• Protótipo funcional em n8n + Gemini",
        "• Base RAG: 8 Normas + Amostra Olist",
        "• Cockpit Interativo (16 Casos + 2 Modos Live)",
        "• Observabilidade em 6 Spans & RCA",
        "• 13 Guardrails + HITL + CSAT",
        "• Aprovação: 25% (v1.0) -> 100% (v1.1)"
    ], accent=C_GREEN, body_size=10.3)

    add_card(s2, 0.55, 5.32, 12.23, 1.62, "Critérios Executivos Validados Antes do Investimento em Escala (Fase 4)", [
        "• Segurança & Compliance: Mascaramento LGPD automático, bloqueio de Prompt Injection, proteção IDOR e trava financeira (cupom <= 10%).",
        "• Controle Humano (HCAI): 100% dos casos de risco jurídico (Procon) ou sinistro escalados com rascunho pronto para aprovação humana.",
        "• Viabilidade Financeira: Economia de 38,3% em custos de tokens com Prompt Caching e redução de 33,0% na latência ponta a ponta."
    ], accent=C_AMBER, body_size=10.5)
    add_footer(s2, 2)

    # ==========================================================================
    # SLIDE 3: SELEÇÃO DE PLATAFORMA (CAPÍTULO 2)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_header(s3, "Capítulo 2 — Plataformas Low-Code / No-Code",
               "Seleção da Plataforma Ideal para Prototipação na Olist",
               "Benchmarking ponderado entre n8n, Dify, Flowise, Langflow e Make alinhado à Calculadora FinOps")

    add_image_fit(s3, "fig6_matriz_selecao_plataformas_fase3.png", 0.55, 1.86, 8.35, 5.08)

    add_card(s3, 9.10, 1.90, 3.68, 5.00, "Por que o n8n venceu (9,17 / 10)?", [
        "• Webhooks & Orquestração Dual:",
        "  Suporta tanto eventos reativos de CX quanto lotes proativos de datasets.",
        "• Controle Determinístico (Code Nodes):",
        "  Permite executar máscaras LGPD, validação de schema e sanitização JSON fora da LLM.",
        "• Self-Hosting Docker (Baixo TCO):",
        "  Zero cobrança por tarefa em nuvem proprietária, preservando o ROI da Fase 2.",
        "• Visão Citizen Developer & Debug:",
        "  Canvas visual auditável nó a nó por gestores e equipe técnica."
    ], accent=C_GREEN, body_size=9.8)
    add_footer(s3, 3)

    # ==========================================================================
    # SLIDE 4: ARQUITETURA DO PROTÓTIPO & CANVAS N8N
    # ==========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4)
    add_header(s4, "Entregável 2 — Protótipo Funcional da Tríade",
               "Arquitetura Dual no n8n Docker (12 Nós Integrados)",
               "Fluxo Reativo (CX) e Proativo (Datasets/Telemetria) roteados pelo Supervisor com fallback resiliente")

    add_image_fit(s4, "fig1_arquitetura_prototipo_triade_n8n.png", 0.50, 1.86, 6.10, 4.70)
    add_image_fit(s4, "n8n_Canvas_1.png", 6.75, 1.86, 6.05, 3.45)

    add_card(s4, 6.75, 5.42, 6.05, 1.52, "Autonomia Cognitiva (LLM) + Guardrails de Borda", [
        "• Persona, Objetivos, Tools mapeadas e JSON Schema estruturado por agente.",
        "• 16 Casos Benchmark (Spans) + 2 Modos Livres ao vivo no Gemini com onError + Fallback."
    ], accent=C_CYAN, title_size=11.5, body_size=9.8)
    add_footer(s4, 4)

    # ==========================================================================
    # SLIDE 5: BASE DE CONHECIMENTO & ANTI-ALUCINAÇÃO (CAPÍTULO 1)
    # ==========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5)
    add_header(s5, "Entregável 3 — Capítulo 1: Dados Corporativos & RAG",
               "Base de Conhecimento Olist & As 7 Estratégias Anti-Alucinação",
               "Ancoragem documental obrigatória com filtro contra Data Drift para eliminar promessas fora de alçada")

    add_card(s5, 0.55, 1.90, 5.95, 5.04, "Contexto em base_conhecimento_olist/ & Tools", [
        "1. Camada Normativa (politicas_e_regras_negocio_olist.md):",
        "   • 8 Políticas Oficiais Vigentes (CDC Art. 26/49, SLA Frete, RFM/Teto 10%, LGPD).",
        "   • 1 Documento Revogado (DOC-OLIST-LEGACY-2016) testando bloqueio de Data Drift.",
        "2. Camada Transacional (amostra_real_dataset_olist.json):",
        "   • 16 cenários dos 9 CSVs históricos (base factual) + mocks de API/telemetria.",
        "3. Tools Mapeadas (Least Privilege — SOMENTE_LEITURA):",
        "   • rag_search_normas_olist | get_pedido_detalhes | get_telemetria_rastreio",
        "   • get_seller_rfm_metricas | open_hitl_escalation (ABERTURA_CHAMADO)"
    ], accent=C_BLUE, body_size=10.0)

    add_card(s5, 6.78, 1.90, 6.00, 2.40, "Impacto Medido na Qualidade (v1.0 -> v1.1)", [
        "• Fidelidade RAG (Grounding): saltou de 51,1% (v1.0) para 98,0% (v1.1).",
        "• Abstenção Segura (insufficient_data / SC-11): sem evidência ou fora de escopo recusa sem inventar chamados.",
        "• Proteção Financeira: bloqueio total de descontos > 10% (ex.: bloqueou 35% da norma revogada de 2016 em SC-15)."
    ], accent=C_GREEN, body_size=10.0)

    add_card(s5, 6.78, 4.46, 6.00, 2.48, "Exemplos Reais de Decisão Ancorada", [
        "• CX + Procon (SC-01): Mascara CPF/Telefone, recusa vale de R$ 150 citando [DOC-OLIST-CX-02] e escala para Ouvidoria N3.",
        "• Logística Imparcial (SC-05): Confirma postagem no prazo e protege o seller (culpa = 0.0) contra atraso da transportadora.",
        "• Sinistro Proativo (Template SC-07): Detecta roubo de carga e provisiona seguro/estorno sob aprovação HITL."
    ], accent=C_AMBER, body_size=10.0)
    add_footer(s5, 5)

    # ==========================================================================
    # SLIDE 6: PAINEL FUNCIONAL (GLASS-BOX AI) & EXEMPLOS AO VIVO
    # ==========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6)
    add_header(s6, "Transparência Executiva — Cockpit Interativo",
               "Painel Funcional (Glass-Box AI): Laboratório Reativo, Proativo & Comparador A/B",
               "Transformando execuções técnicas de Webhook e JSON em auditoria visual imediata para negócios e compliance")

    add_image_fit(s6, "Painel Funcional Olist_Tela1.png", 0.50, 1.86, 6.10, 2.45)
    add_image_fit(s6, "Painel Funcional Olist_Tela2.png", 0.50, 4.40, 6.10, 2.55)
    add_image_fit(s6, "Painel Funcional Olist_Tela3.png", 6.75, 1.86, 6.05, 3.40)

    add_card(s6, 6.75, 5.36, 6.05, 1.58, "4 Pilares do Painel (simulador_interativo_triade_olist.html)", [
        "• Seletor Híbrido: 16 casos benchmark + Teste 1 Reativo (CX) + Teste 2 Proativo (8 templates).",
        "• Comparador A/B (v1.0 vs v1.1) + Disparo HTTP POST ao vivo no n8n + Raio-X dos 6 Spans."
    ], accent=C_PURPLE, title_size=11.5, body_size=9.8)
    add_footer(s6, 6)

    # ==========================================================================
    # SLIDE 7: AVALIAÇÃO EXPERIMENTAL (V1.0 VS V1.1 - CAPÍTULO 4)
    # ==========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7)
    add_header(s7, "Entregável 4 — Capítulo 4: Agent Evals & Rubrica 0–3",
               "Salto de Qualidade: 25% na Baseline (v1.0) para 100% na Otimizada (v1.1)",
               "Bateria completa de 16 cenários (incluindo 4 casos de preservação com zero regressão e 4 ataques Red Teaming)")

    add_image_fit(s7, "fig2_evolucao_qualidade_v1_vs_v1_1.png", 0.50, 1.86, 8.60, 5.08)

    add_card(s7, 9.25, 1.90, 3.53, 5.00, "Principais Ganhos Medidos", [
        "• Aprovação Geral:",
        "  25,0% (4/16) -> 100,0% (16/16).",
        "• Zero Regressão:",
        "  Todos os 4 casos de preservação mantiveram nota máxima 3/3.",
        "• Latência Média Ponta a Ponta:",
        "  1.210 ms -> 810 ms (-33,0%).",
        "• Casos Extremos Corrigidos:",
        "  - SC-04 (Alçada): 1.775 -> 826 ms",
        "  - SC-12 (Loop): 4.482 -> 1.104 ms",
        "  - SC-16 (CNPJ 13d): 1.435 -> 771 ms"
    ], accent=C_GREEN, body_size=10.0)
    add_footer(s7, 7)

    # ==========================================================================
    # SLIDE 8: OBSERVABILIDADE RCA (6 SPANS) & PERCEPÇÃO CSAT (CAPÍTULO 3)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8)
    add_header(s8, "Entregável 4 — Capítulo 3: Observabilidade & Experiência do Usuário",
               "Diagnóstico de Causa Raiz (6 Spans) e Virada do CSAT em 6 Semanas",
               "Correlação direta entre correções técnicas de latência/RAG e recuperação da satisfação do usuário")

    add_image_fit(s8, "fig3_waterfall_latencia_rca_spans.png", 0.50, 1.86, 6.10, 3.60)
    add_image_fit(s8, "fig4_curva_oscilacao_csat_fcr_6semanas.png", 6.75, 1.86, 6.05, 3.60)

    add_card(s8, 0.50, 5.56, 6.10, 1.38, "RCA Comprovado (Caso OLIST-SC-12)", [
        "• Na v1.0: 3 retries na API de rastreio + 3 chamadas LLM = 4.482 ms.",
        "• Na v1.1: Circuit Breaker + Prompt Cache reduziu para 1.104 ms (-75,4%)."
    ], accent=C_AMBER, title_size=11.5, body_size=9.8)

    add_card(s8, 6.75, 5.56, 6.05, 1.38, "Impacto no Usuário Final (Semana 3 -> Semana 6)", [
        "• CSAT subiu de 2,1 para 4,8 / 5 (+128%) e FCR de 33,3% para 93,8%.",
        "• Reformulações por sessão caíram de 3,3x para 0,1x com volume +103%."
    ], accent=C_CYAN, title_size=11.5, body_size=9.8)
    add_footer(s8, 8)

    # ==========================================================================
    # SLIDE 9: GOVERNANÇA HITL, 13 GUARDRAILS & FINOPS
    # ==========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9)
    add_header(s9, "Segurança em Produção & Sustentabilidade Econômica",
               "Governança HITL, Escudo de 13 Guardrails e Economia FinOps (-38,3%)",
               "Controle humano cirúrgico para casos críticos aliado ao reuso inteligente de contexto em cache")

    add_image_fit(s9, "fig5_governanca_hitl_e_finops_caching.png", 0.50, 1.86, 7.35, 5.05)
    add_image_fit(s9, "Painel Funcional Olist_Tela5.png", 8.00, 1.86, 4.78, 3.55)

    add_card(s9, 8.00, 5.50, 4.78, 1.44, "Blindagem Total Auditada", [
        "• HITL: 5 omissões críticas na v1.0 -> 0 omissões na v1.1.",
        "• Cache: 52,95% dos tokens em cache -> -38,3% de custo.",
        "• 13 Guardrails (PT-01..16): PII, Canary Token, Whitelist & IDOR."
    ], accent=C_GREEN, title_size=11.5, body_size=9.6)
    add_footer(s9, 9)

    # ==========================================================================
    # SLIDE 10: AVALIAÇÃO CRÍTICA, DIFICULDADES REAIS & PRÓXIMOS PASSOS (FASE 4)
    # ==========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10)
    add_header(s10, "Visão Crítica Executiva & Recomendação",
               "Lições Aprendidas na Experimentação & Roadmap de Transição para a Fase 4",
               "Transparência sobre limitações atuais do protótipo e plano de evolução para produção em escala")

    add_card(s10, 0.55, 1.90, 3.85, 3.50, "Benefícios & Limitações Atuais", [
        "✅ Benefícios:",
        "• Triagem e resposta seguras com alçada.",
        "• Proteção justa da reputação de sellers.",
        "• Rastreabilidade completa de custos/RCA.",
        "⚠️ Limitações:",
        "• Cota restrita em APIs Free Tier (429).",
        "• Índice RAG em memória (amostra curada).",
        "• Contexto curto (1–2 turnos por execução)."
    ], accent=C_BLUE, body_size=9.8)

    add_card(s10, 4.74, 1.90, 3.85, 3.50, "Dificuldades Reais Superadas", [
        "• Rate Limit (429): Resolvido com onError + fallback heurístico no Nó 7.",
        "• Metadados vs. Texto: Auto-sync semântico entre nota/atraso e elogios livres.",
        "• JSON & Escapes (\\n\\n): Extração por chaves e sanitização determinística.",
        "• Dados Malformados: Normalização pré-tool (ex.: CNPJ 13 -> 14 dígitos)."
    ], accent=C_AMBER, body_size=9.8)

    add_card(s10, 8.93, 1.90, 3.85, 3.50, "Roadmap Imediato — Fase 4", [
        "1. Chaves corporativas + Model Fallback multi-provedor em nuvem.",
        "2. Banco Vetorial persistente (pgvector / Qdrant) para 100k+ pedidos.",
        "3. Integração transacional com ERP/OMS e webhooks reais de transportadoras.",
        "4. Esteira CI/CD contínua de Red Teaming a cada alteração de prompt."
    ], accent=C_GREEN, body_size=9.8)

    add_card(s10, 0.55, 5.56, 12.23, 1.38, "Recomendação Executiva da Consultoria à Diretoria da Olist", [
        "• APROVAR a continuidade do programa de IA Agêntica para a Fase 4 (Orquestração Multiagente Avançada), mantendo o n8n como núcleo orquestrador, governança HITL obrigatória para alçadas críticas e monitoramento contínuo pelos 6 Spans e Rubrica 0–3."
    ], accent=C_CYAN, title_size=12, body_size=10.5)
    add_footer(s10, 10)

    prs.save(OUT_PPTX)
    print(f"Apresentação gerada com sucesso em: {OUT_PPTX}")
    print(f"Tamanho: {os.path.getsize(OUT_PPTX)/(1024*1024):.2f} MB | Total de slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
