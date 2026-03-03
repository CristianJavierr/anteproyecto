"""
CSS global — Industrial design system.
Estética limpia, oscura, monoespaciada. Sin decoración innecesaria.
"""


def get_css() -> str:
    """Retorna el CSS industrial de la aplicación."""
    return """
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap">
<style>
    html, body {
        font-family: 'Inter', -apple-system, system-ui, sans-serif;
        -webkit-font-smoothing: antialiased;
    }

    /* Ocultar el botón de collapse del sidebar que muestra texto roto */
    [data-testid="collapsedControl"] {
        font-size: 0 !important;
        width: 2.5rem;
        height: 2.5rem;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #111 !important;
        border: 1px solid #222 !important;
        border-radius: 6px !important;
        cursor: pointer;
    }
    [data-testid="collapsedControl"]::after {
        content: '>';
        font-size: 1rem;
        font-family: 'IBM Plex Mono', monospace;
        color: #888;
        font-weight: 700;
    }

    /* ── FONDO ───────────────────────────────────────────────────────── */
    .stApp {
        background: #000000;
    }

    #MainMenu, footer { visibility: hidden; }

    /* Ocultar decoración del header pero mantener el botón del sidebar */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* ── HERO ────────────────────────────────────────────────────────── */
    .hero {
        border-bottom: 1px solid #1a1a1a;
        padding: 2.8rem 0 2.2rem;
        margin-bottom: 2rem;
    }
    .hero-title {
        font-size: 1.8rem;
        font-weight: 600;
        color: #ededed;
        letter-spacing: -0.5px;
        margin-bottom: 0.5rem;
    }
    .hero-sub {
        color: #666;
        font-size: 0.9rem;
        font-weight: 400;
        line-height: 1.6;
    }

    /* ── MÉTRICAS ────────────────────────────────────────────────────── */
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1px;
        background: #1a1a1a;
        border: 1px solid #1a1a1a;
        border-radius: 8px;
        overflow: hidden;
        margin: 1.5rem 0;
    }
    .m-card {
        background: #0a0a0a;
        padding: 1.6rem 1.2rem;
        text-align: center;
        transition: background 0.2s ease;
    }
    .m-card:hover {
        background: #111;
    }
    .m-card .m-label {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.65rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.6rem;
    }
    .m-card .m-value {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 2.4rem;
        font-weight: 700;
        line-height: 1;
    }

    .m-card.m-total .m-label { color: #555; }
    .m-card.m-total .m-value { color: #ededed; }

    .m-card.m-safe .m-label { color: #2d6a3e; }
    .m-card.m-safe .m-value { color: #22c55e; }

    .m-card.m-danger .m-label { color: #7f2020; }
    .m-card.m-danger .m-value { color: #ef4444; }

    /* ── ALERTAS ─────────────────────────────────────────────────────── */
    .alert {
        border-radius: 6px;
        padding: 0.9rem 1.2rem;
        margin: 1.2rem 0;
        font-size: 0.85rem;
        font-weight: 400;
        display: flex;
        align-items: flex-start;
        gap: 0.8rem;
        line-height: 1.5;
    }
    .alert .alert-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        margin-top: 0.45rem;
        flex-shrink: 0;
    }
    .alert-danger {
        background: #0a0a0a;
        border: 1px solid #2a1515;
        color: #a3a3a3;
    }
    .alert-danger .alert-dot { background: #ef4444; }
    .alert-danger strong { color: #ef4444; }

    .alert-success {
        background: #0a0a0a;
        border: 1px solid #152a15;
        color: #a3a3a3;
    }
    .alert-success .alert-dot { background: #22c55e; }
    .alert-success strong { color: #22c55e; }

    .alert-warning {
        background: #0a0a0a;
        border: 1px solid #2a2215;
        color: #a3a3a3;
    }
    .alert-warning .alert-dot { background: #eab308; }
    .alert-warning strong { color: #eab308; }

    /* ── ENCABEZADOS DE SECCIÓN ──────────────────────────────────────── */
    .sec-header {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.7rem;
        font-weight: 500;
        color: #555;
        text-transform: uppercase;
        letter-spacing: 2px;
        padding: 0.6rem 0;
        margin-bottom: 0.6rem;
        border-bottom: 1px solid #1a1a1a;
    }

    /* ── SIDEBAR ─────────────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {
        background: #0d0d0d;
        border-right: 1px solid #222;
    }
    section[data-testid="stSidebar"] .stMarkdown h4 {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #888;
        margin-top: 0.4rem;
        margin-bottom: 0.6rem;
    }

    .sidebar-brand {
        padding: 1.2rem 0 0.5rem 0;
    }
    .sidebar-brand .brand-name {
        font-size: 0.95rem;
        font-weight: 600;
        color: #ededed;
        letter-spacing: -0.3px;
    }
    .sidebar-brand .brand-tag {
        display: block;
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.65rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: 0.25rem;
    }

    .divider {
        height: 1px;
        background: #1a1a1a;
        margin: 0.8rem 0;
        border: none;
    }

    /* ── BADGES ──────────────────────────────────────────────────────── */
    .badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.3rem 0.7rem;
        border-radius: 4px;
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.65rem;
        font-weight: 500;
        letter-spacing: 0.5px;
    }
    .badge-active {
        background: #0a0a0a;
        color: #22c55e;
        border: 1px solid #152a15;
    }
    .badge-inactive {
        background: #0a0a0a;
        color: #555;
        border: 1px solid #1a1a1a;
    }
    .badge-dot {
        width: 5px;
        height: 5px;
        border-radius: 50%;
        display: inline-block;
    }
    .badge-active .badge-dot { background: #22c55e; }
    .badge-inactive .badge-dot { background: #555; }

    /* ── FILE UPLOADER ───────────────────────────────────────────────── */
    [data-testid="stFileUploader"] section {
        border: 1px dashed #222 !important;
        border-radius: 6px !important;
        background: #050505 !important;
        padding: 2rem !important;
        transition: border-color 0.2s ease;
    }
    [data-testid="stFileUploader"] section:hover {
        border-color: #333 !important;
    }

    /* ── EMPTY STATE ─────────────────────────────────────────────────── */
    .empty-state {
        text-align: center;
        padding: 4rem 2rem;
        border: 1px dashed #1a1a1a;
        border-radius: 6px;
        margin-top: 1rem;
    }
    .empty-state .empty-label {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-size: 0.7rem;
        color: #333;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.8rem;
    }
    .empty-state .empty-text {
        color: #444;
        font-size: 0.85rem;
        line-height: 1.6;
    }

    /* ── BOTONES ─────────────────────────────────────────────────────── */
    .stButton > button {
        border-radius: 6px;
        font-weight: 500;
        font-size: 0.85rem;
        padding: 0.5rem 1.2rem;
        transition: all 0.15s ease;
        border: 1px solid #333 !important;
        background: #0a0a0a !important;
        color: #ededed !important;
    }
    .stButton > button:hover {
        background: #111 !important;
        border-color: #444 !important;
    }

    /* ── IMÁGENES ────────────────────────────────────────────────────── */
    [data-testid="stImage"] img {
        border-radius: 4px;
        border: 1px solid #1a1a1a;
    }

    /* ── PROGRESS BAR ────────────────────────────────────────────────── */
    .stProgress > div > div {
        background: #ededed;
        border-radius: 2px;
    }

    /* ── EXPANDER ────────────────────────────────────────────────────── */
    .streamlit-expanderHeader {
        font-size: 0.85rem;
        font-weight: 500;
        background: transparent;
    }

    /* ── DATAFRAME ───────────────────────────────────────────────────── */
    .stDataFrame {
        border-radius: 6px;
        overflow: hidden;
        border: 1px solid #1a1a1a;
    }

    /* ── SLIDER ──────────────────────────────────────────────────────── */
    .stSlider [data-testid="stThumbValue"] {
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        font-weight: 600;
    }

    /* ── FOOTER ──────────────────────────────────────────────────────── */
    .app-footer {
        text-align: center;
        padding: 2rem 0 1rem;
        margin-top: 3rem;
        border-top: 1px solid #1a1a1a;
        font-family: 'IBM Plex Mono', 'SF Mono', monospace;
        color: #333;
        font-size: 0.6rem;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
</style>
"""
