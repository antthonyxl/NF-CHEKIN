"""Camada visual: modo claro/escuro, cabeçalhos, cartões KPI e estados vazios.

Somente HTML gerado pelo servidor, com escape em todos os campos de origem externa.
"""
from __future__ import annotations

import html

import streamlit as st

TEMAS = {
    "light": {
        "bg": "#F2F5F6", "surface": "#FFFFFF", "surface_alt": "#EAF0F2",
        "text": "#10343D", "muted": "#657B84", "line": "#D8E3E6",
        "head": "#10343D", "head_text": "#FFFFFF", "orange": "#EB963E",
        "teal": "#1E7D90", "blue": "#2388F7", "positive": "#13847A",
        "danger": "#CB5438", "grid": "#DCE6E9", "shadow": "rgba(16,52,61,.045)",
        "sidebar_start": "#153F50", "sidebar_end": "#0B2633", "hover": "#F5F8F9",
        "input_bg": "#FFFFFF", "input_text": "#10343D", "input_muted": "#657B84",
    },
    "dark": {
        "bg": "#0B1720", "surface": "#132633", "surface_alt": "#1E3845",
        "text": "#E9F2F4", "muted": "#AAC0C8", "line": "#31505D",
        "head": "#0B3945", "head_text": "#F9FFFF", "orange": "#F5AA5E",
        "teal": "#62C6D3", "blue": "#66AFFF", "positive": "#70D5B4",
        "danger": "#FF967E", "grid": "#34515E", "shadow": "rgba(0,0,0,.15)",
        "sidebar_start": "#124F9C", "sidebar_end": "#072845", "hover": "#1B3441",
        # Contraste garantido mesmo com o tema nativo Streamlit configurado como light:
        # campos claros usam SEMPRE texto escuro.
        "input_bg": "#EDF4F8", "input_text": "#10343D", "input_muted": "#536F7B",
    },
}


def paleta(escuro: bool) -> dict[str, str]:
    return TEMAS["dark" if escuro else "light"]


def texto_seguro(valor: object) -> str:
    return html.escape("" if valor is None else str(valor), quote=True)


def aplicar_tema(escuro: bool) -> None:
    t = paleta(escuro)
    variaveis = "\n".join(f"--aq-{chave.replace('_','-')}: {valor};" for chave, valor in t.items())
    css = '''
    <style>
    :root {__VARS__}
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
      background: var(--aq-bg) !important; color:var(--aq-text) !important;
    }
    .block-container {max-width:1440px; padding:2.5rem 2.25rem 3.5rem;}
    [data-testid="stAppViewContainer"] p, [data-testid="stAppViewContainer"] label,
    [data-testid="stAppViewContainer"] h1, [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3, [data-testid="stAppViewContainer"] h4,
    [data-testid="stAppViewContainer"] li {color:var(--aq-text); font-family:'Segoe UI',Arial,sans-serif;}
    [data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"] p,
    [data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p {color:var(--aq-muted) !important;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-color:var(--aq-line) !important; background:var(--aq-surface) !important; border-radius:16px !important;}
    [data-testid="stVerticalBlockBorderWrapper"] > div {border-radius:16px !important;}
    /* Inputs e seletores BaseWeb com contraste consistente em ambos os modos. */
    [data-testid="stAppViewContainer"] [data-baseweb="select"],
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div > div,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] [role="combobox"],
    [data-testid="stAppViewContainer"] [data-baseweb="base-input"],
    [data-testid="stAppViewContainer"] [data-baseweb="base-input"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="input"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="textarea"] > div {
      background-color:var(--aq-input-bg) !important;
      color:var(--aq-input-text) !important;
      border-color:var(--aq-line) !important;
      -webkit-text-fill-color:var(--aq-input-text) !important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] *,
    [data-testid="stAppViewContainer"] [data-baseweb="input"] *,
    [data-testid="stAppViewContainer"] [data-baseweb="textarea"] *,
    [data-testid="stAppViewContainer"] [role="combobox"] *,
    [data-testid="stAppViewContainer"] input,
    [data-testid="stAppViewContainer"] textarea {
      color:var(--aq-input-text) !important;
      caret-color:var(--aq-input-text) !important;
      -webkit-text-fill-color:var(--aq-input-text) !important;
    }
    [data-testid="stAppViewContainer"] input::placeholder,
    [data-testid="stAppViewContainer"] textarea::placeholder,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] input::placeholder {
      color:var(--aq-input-muted) !important;
      opacity:1 !important;
      -webkit-text-fill-color:var(--aq-input-muted) !important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] svg {
      fill:var(--aq-input-muted) !important;
      color:var(--aq-input-muted) !important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] [aria-disabled="true"] {
      opacity:.8 !important;
    }
    /* Chips do multiselect. */
    [data-testid="stAppViewContainer"] [data-baseweb="tag"] {
      background:var(--aq-surface-alt) !important;
      border:1px solid var(--aq-line) !important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="tag"] *,
    [data-testid="stAppViewContainer"] [data-baseweb="tag"] span {
      color:var(--aq-text) !important;
      -webkit-text-fill-color:var(--aq-text) !important;
    }
    /* Dropdowns e popovers (montados fora de stAppViewContainer). */
    [data-baseweb="popover"], [data-baseweb="popover"] > div,
    [data-baseweb="menu"], [role="listbox"] {
      background:var(--aq-surface) !important;
      border-color:var(--aq-line) !important;
      color:var(--aq-text) !important;
    }
    [role="option"], [data-baseweb="menu"] li, [data-baseweb="popover"] li,
    [data-baseweb="popover"] [role="option"], [data-baseweb="menu"] [role="option"] {
      color:var(--aq-text) !important;
      -webkit-text-fill-color:var(--aq-text) !important;
    }
    [role="option"]:hover, [data-baseweb="menu"] li:hover,
    [data-baseweb="popover"] [role="option"]:hover, [data-baseweb="menu"] [role="option"]:hover {
      background:var(--aq-surface-alt) !important;
    }
    /* Abas e botões. */
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] button p {color:var(--aq-muted) !important;}
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] button[aria-selected="true"] p {color:var(--aq-blue) !important;}
    [data-testid="stAppViewContainer"] [data-testid="stButton"] button,
    [data-testid="stAppViewContainer"] [data-testid="stDownloadButton"] button {
      border-radius:10px; border-color:var(--aq-line);
    }
    [data-testid="stAppViewContainer"] button[kind="primary"],
    [data-testid="stAppViewContainer"] [data-testid="stButton"] button[kind="primary"] {
      background:#217DE1 !important; border-color:#217DE1 !important;
      color:#FFFFFF !important; -webkit-text-fill-color:#FFFFFF !important;
    }
    [data-testid="stAppViewContainer"] [data-testid="stButton"] button[kind="primary"] p,
    [data-testid="stAppViewContainer"] [data-testid="stButton"] button[kind="primary"] span {
      color:#FFFFFF !important; -webkit-text-fill-color:#FFFFFF !important;
    }
    [data-testid="stAppViewContainer"] button[kind="secondary"],
    [data-testid="stAppViewContainer"] [data-testid="stButton"] button[kind="secondary"]:not(:disabled) {
      background:var(--aq-surface) !important;
      color:var(--aq-text) !important; -webkit-text-fill-color:var(--aq-text) !important;
    }
    /* Barra lateral. */
    [data-testid="stSidebar"] {
      background:linear-gradient(170deg,var(--aq-sidebar-start) 0%,var(--aq-sidebar-end) 100%) !important;
      border-right:0 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p,
    [data-testid="stSidebar"] label {color:#EDF7FF !important;}
    [data-testid="stSidebar"] hr {border-color:rgba(255,255,255,.25);}
    [data-testid="stSidebar"] [data-testid="stButton"] button {
      min-height:48px; width:100%; text-align:left !important;
      justify-content:flex-start !important; border:1px solid transparent !important;
      border-radius:12px; padding-left:18px; font-size:.92rem; font-weight:650;
      transition:background .15s ease, transform .15s ease;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="secondary"] {
      color:#F9FCFF !important; background:transparent !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="secondary"]:hover {
      background:rgba(255,255,255,.16) !important; transform:translateX(2px);
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] {
      color:#124B87 !important; background:#F2F9FF !important;
      box-shadow:0 5px 14px rgba(0,42,90,.12); border-left:4px solid #F5A24A !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] p {color:#124B87 !important;}
    [data-testid="stSidebar"] [data-testid="stToggle"] p {color:#F9FCFF !important;}
    .aq-brand {margin:20px 0 3px;color:white;font-size:2.3rem;line-height:1.04;font-weight:900;letter-spacing:-.045em;}
    .aq-brand small {color:#E3F6FF;font-size:.7rem;letter-spacing:.22em;display:block;margin-top:12px;font-weight:600;}
    .aq-sidebar-label {color:#D0E9FC;font-size:.73rem;letter-spacing:.15em;text-transform:uppercase;margin:8px 0 11px;}
    /* Cabeçalhos, KPIs e estados vazios. */
    .aq-title {color:var(--aq-text);font-size:clamp(1.65rem,2.5vw,2.45rem);font-weight:850;letter-spacing:-.045em;line-height:1.16;margin:3px 0 8px;}
    .aq-overline {color:var(--aq-teal);font-size:.73rem;letter-spacing:.16em;font-weight:750;text-transform:uppercase;}
    .aq-subtitle {color:var(--aq-muted);font-size:.97rem;line-height:1.5;margin:0 0 1.25rem;}
    .aq-section-title {color:var(--aq-text);font-size:1.4rem;font-weight:820;letter-spacing:-.02em;margin:12px 0 4px;}
    .aq-section-sub {color:var(--aq-muted);font-size:.88rem;margin:0 0 18px;}
    .aq-card {background:var(--aq-surface);border:1px solid var(--aq-line);border-radius:16px;padding:20px 22px;min-height:150px;box-sizing:border-box;box-shadow:0 6px 22px var(--aq-shadow);}
    .aq-card-label {font-size:.78rem;color:var(--aq-muted);font-weight:600;}
    .aq-card-value {font-size:clamp(1.3rem,1.9vw,1.85rem);font-variant-numeric:tabular-nums;overflow-wrap:anywhere;font-weight:840;color:var(--aq-text);line-height:1.25;margin:10px 0 5px;letter-spacing:-.03em;}
    .aq-card-note {font-size:.76rem;color:var(--aq-muted);}
    .aq-kpi-accent {border-top:4px solid var(--aq-teal);}
    .aq-kpi-orange {border-top-color:var(--aq-orange);}
    .aq-kpi-blue {border-top-color:var(--aq-blue);}
    .aq-empty {border:1px dashed var(--aq-line);border-radius:15px;background:var(--aq-surface-alt);padding:28px 24px;margin:10px 0 18px;}
    .aq-empty-title {font-size:1.1rem;font-weight:780;color:var(--aq-text);margin-bottom:9px;}
    .aq-empty-text {color:var(--aq-muted);font-size:.9rem;line-height:1.55;}
    [data-testid="stExpander"] details {border-color:var(--aq-line) !important; background:var(--aq-surface) !important;}
    [data-testid="stExpander"] summary p {color:var(--aq-text) !important;}
    [data-testid="stWidgetLabel"] p {color:var(--aq-muted) !important;}
    @media(max-width:900px) {
      .block-container {padding:1rem .85rem 2rem;}
      .aq-card {padding:16px;}
    }
    </style>
    '''.replace("__VARS__", variaveis)
    st.markdown(css, unsafe_allow_html=True)


def cabecalho(titulo: str, subtitulo: str, etiqueta: str = "CONTROLE OPERACIONAL / ENTRADA DE NF") -> None:
    st.markdown(
        f'<div class="aq-overline">{texto_seguro(etiqueta)}</div>'
        f'<div class="aq-title">{texto_seguro(titulo)}</div>'
        f'<div class="aq-subtitle">{texto_seguro(subtitulo)}</div>',
        unsafe_allow_html=True,
    )


def kpi(label: str, valor: str, legenda: str, cor: str = "teal") -> None:
    css_cor = "aq-kpi-orange" if cor == "orange" else "aq-kpi-blue" if cor == "blue" else ""
    st.markdown(
        f'<div class="aq-card aq-kpi-accent {css_cor}">'
        f'<div class="aq-card-label">{texto_seguro(label)}</div>'
        f'<div class="aq-card-value">{texto_seguro(valor)}</div>'
        f'<div class="aq-card-note">{texto_seguro(legenda)}</div></div>',
        unsafe_allow_html=True,
    )


def secao(titulo: str, descricao: str = "") -> None:
    st.markdown(
        f'<div class="aq-section-title">{texto_seguro(titulo)}</div>'
        f'<div class="aq-section-sub">{texto_seguro(descricao)}</div>',
        unsafe_allow_html=True,
    )


def vazio(titulo: str, descricao: str) -> None:
    st.markdown(
        f'<div class="aq-empty"><div class="aq-empty-title">{texto_seguro(titulo)}</div>'
        f'<div class="aq-empty-text">{texto_seguro(descricao)}</div></div>',
        unsafe_allow_html=True,
    )
