"""
Componentes HTML reutilizables — Industrial design system.
Sin emojis. Markup limpio y minimalista.
"""

import streamlit as st


def render_hero():
    """Renderiza el header principal de la aplicación."""
    st.markdown("""
    <div class="hero">
        <div class="hero-title">Safety Helmet Detector</div>
        <div class="hero-sub">
            Sistema de deteccion de cascos de seguridad en tiempo real.
            Analiza imagenes, video o transmisiones en vivo.
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar_brand():
    """Renderiza el logo/marca en el sidebar."""
    st.markdown("""
    <div class="sidebar-brand">
        <span class="brand-name">Safety Detector</span>
        <span class="brand-tag">YOLOv8 engine</span>
    </div>
    """, unsafe_allow_html=True)


def render_divider():
    """Renderiza un separador."""
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


def render_badge(is_active: bool):
    """Renderiza un badge de estado del modelo."""
    if is_active:
        st.markdown(
            '<span class="badge badge-active">'
            '<span class="badge-dot"></span>Modelo activo</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="badge badge-inactive">'
            '<span class="badge-dot"></span>Sin modelo</span>',
            unsafe_allow_html=True,
        )


def render_footer():
    """Renderiza el footer de la aplicación."""
    st.markdown(
        '<div class="app-footer">YOLOv8 &middot; Streamlit &middot; OpenCV &middot; Python</div>',
        unsafe_allow_html=True,
    )


def render_metrics(summary: dict):
    """
    Renderiza las tarjetas de métricas y la alerta correspondiente.

    Args:
        summary: dict con claves "helmet" y "head" indicando los conteos.
    """
    total = summary["helmet"] + summary["head"]

    st.markdown(f"""
    <div class="metrics-grid">
        <div class="m-card m-total">
            <div class="m-label">Total</div>
            <div class="m-value">{total}</div>
        </div>
        <div class="m-card m-safe">
            <div class="m-label">Con casco</div>
            <div class="m-value">{summary["helmet"]}</div>
        </div>
        <div class="m-card m-danger">
            <div class="m-label">Sin casco</div>
            <div class="m-value">{summary["head"]}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Alerta contextual
    if summary["head"] > 0:
        render_alert(
            tipo="danger",
            title="Alerta de seguridad",
            message=f"Se detectaron <strong>{summary['head']}</strong> persona(s) sin casco.",
        )
    elif total > 0:
        render_alert(
            tipo="success",
            title="Area segura",
            message="Todas las personas detectadas llevan casco de seguridad.",
        )


def render_alert(tipo: str, title: str, message: str):
    """
    Renderiza una alerta personalizada.

    Args:
        tipo: "danger", "success" o "warning"
        title: Título en negrita
        message: Mensaje (puede contener HTML)
    """
    st.markdown(f"""
    <div class="alert alert-{tipo}">
        <div class="alert-dot"></div>
        <div>
            <strong>{title}</strong> &mdash;
            <span>{message}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_section_header(text: str):
    """Renderiza un encabezado de sección estilizado."""
    st.markdown(
        f'<div class="sec-header">{text}</div>',
        unsafe_allow_html=True,
    )


def render_empty_state(label: str, text: str):
    """Renderiza un estado vacío con texto guía."""
    st.markdown(f"""
    <div class="empty-state">
        <div class="empty-label">{label}</div>
        <div class="empty-text">{text}</div>
    </div>
    """, unsafe_allow_html=True)


def render_detections_table(detections: list, class_labels: dict):
    """
    Renderiza una tabla expandible con el detalle de cada detección.

    Args:
        detections: Lista de dicts con "class", "confidence", "bbox".
        class_labels: Mapeo de nombre de clase a etiqueta en español.
    """
    if not detections:
        return

    with st.expander("Detalle de detecciones", expanded=False):
        import pandas as pd

        rows = []
        for i, det in enumerate(detections, 1):
            rows.append({
                "#": i,
                "Clase": class_labels.get(det["class"], det["class"]),
                "Confianza": f"{det['confidence']:.1%}",
                "Posicion": (
                    f"({det['bbox'][0]}, {det['bbox'][1]}) > "
                    f"({det['bbox'][2]}, {det['bbox'][3]})"
                ),
            })
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
