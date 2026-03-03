"""
Safety Helmet Detector — Interfaz Streamlit
Detecta cascos de seguridad (helmet) y cabezas sin casco (head)
usando un modelo YOLOv8 entrenado.
"""

import streamlit as st
import cv2
import numpy as np
import tempfile
from pathlib import Path

from utils.detector import (
    load_model,
    detect_image,
    detect_video_frame,
    CLASS_LABELS_ES,
)
from styles.css import get_css
from styles.components import (
    render_hero,
    render_sidebar_brand,
    render_divider,
    render_badge,
    render_footer,
    render_metrics,
    render_alert,
    render_section_header,
    render_empty_state,
    render_detections_table,
)


# ─── Configuración de la página ───────────────────────────────────────────────
st.set_page_config(
    page_title="Safety Helmet Detector",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inyectar CSS (definido en styles/css.py)
st.markdown(get_css(), unsafe_allow_html=True)


# ─── Funciones auxiliares ─────────────────────────────────────────────────────
@st.cache_resource
def get_model(path: str):
    """Carga el modelo una sola vez y lo mantiene en caché."""
    return load_model(path)


def find_model_file() -> str | None:
    """Busca automáticamente un archivo .pt dentro de model/."""
    model_dir = Path("model")
    if model_dir.exists():
        pts = list(model_dir.glob("*.pt"))
        if pts:
            return str(pts[0])
    return None


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    render_sidebar_brand()
    render_divider()

    st.markdown("#### Modelo")
    default_model = find_model_file()
    model_path = st.text_input(
        "Ruta del modelo (.pt)",
        value=default_model or "model/best.pt",
        help="Ruta relativa o absoluta al archivo .pt de YOLO.",
        label_visibility="collapsed",
        placeholder="model/best.pt",
    )

    render_divider()

    st.markdown("#### Confianza")
    confidence = st.slider(
        "Umbral de confianza",
        min_value=0.1,
        max_value=1.0,
        value=0.5,
        step=0.05,
        help="Solo se mostrarán detecciones con confianza mayor a este valor.",
        label_visibility="collapsed",
    )
    st.caption(f"Confianza mínima: **{confidence:.0%}**")

    render_divider()

    st.markdown("#### Fuente")
    source_mode = st.radio(
        "Fuente",
        options=["Imagen", "Video", "Webcam"],
        index=0,
        label_visibility="collapsed",
        horizontal=True,
    )

    render_divider()


# ─── Hero Header ──────────────────────────────────────────────────────────────
render_hero()


# ─── Cargar modelo ────────────────────────────────────────────────────────────
model = None
try:
    model = get_model(model_path)
    with st.sidebar:
        render_badge(is_active=True)
except FileNotFoundError:
    with st.sidebar:
        render_badge(is_active=False)
    render_alert(
        tipo="danger",
        title="Modelo no encontrado",
        message=(
            "Coloca tu archivo <code>.pt</code> dentro de la carpeta "
            "<code>model/</code> o indica la ruta correcta en la barra lateral."
        ),
    )
    st.stop()
except Exception as e:
    st.error(f"Error inesperado: {e}")
    st.stop()


# ─── Modo: Imagen ────────────────────────────────────────────────────────────
if source_mode == "Imagen":
    uploaded = st.file_uploader(
        "Sube una imagen para analizar",
        type=["jpg", "jpeg", "png", "bmp", "webp"],
        help="Formatos soportados: JPG, PNG, BMP, WebP",
    )

    if uploaded is not None:
        file_bytes = np.asarray(bytearray(uploaded.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        with st.spinner("Analizando imagen..."):
            result = detect_image(model, image, confidence)

        render_metrics(result["summary"])

        col_orig, col_det = st.columns(2)
        with col_orig:
            render_section_header("Original")
            st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), use_container_width=True)
        with col_det:
            render_section_header("Detecciones")
            st.image(
                cv2.cvtColor(result["annotated_image"], cv2.COLOR_BGR2RGB),
                use_container_width=True,
            )

        render_detections_table(result["detections"], CLASS_LABELS_ES)
    else:
        render_empty_state(
            "Sin entrada",
            "Arrastra una imagen o haz clic en <strong>Browse files</strong> para comenzar",
        )


# ─── Modo: Video ──────────────────────────────────────────────────────────────
elif source_mode == "Video":
    uploaded_video = st.file_uploader(
        "Sube un video para analizar",
        type=["mp4", "avi", "mov", "mkv"],
        help="Formatos soportados: MP4, AVI, MOV, MKV",
    )

    if uploaded_video is not None:
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(uploaded_video.read())
        tfile.close()

        cap = cv2.VideoCapture(tfile.name)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = int(cap.get(cv2.CAP_PROP_FPS)) or 30

        info_col1, info_col2, info_col3 = st.columns(3)
        with info_col1:
            render_section_header(f"Frames: {total_frames}")
        with info_col2:
            render_section_header(f"FPS: {fps}")
        with info_col3:
            process_every = st.selectbox(
                "Procesar cada N frames",
                options=[1, 2, 5, 10, 15],
                index=2,
                help="Menos frames = más rápido, pero puede perder detecciones.",
            )

        frame_placeholder = st.empty()
        metrics_placeholder = st.empty()
        progress_bar = st.progress(0)

        total_helmets = 0
        total_heads = 0
        frame_count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame_count += 1
            progress_bar.progress(min(frame_count / max(total_frames, 1), 1.0))

            if frame_count % process_every != 0:
                continue

            result = detect_video_frame(model, frame, confidence)
            total_helmets += result["summary"]["helmet"]
            total_heads += result["summary"]["head"]

            annotated_rgb = cv2.cvtColor(result["annotated_image"], cv2.COLOR_BGR2RGB)
            frame_placeholder.image(annotated_rgb, use_container_width=True)

            with metrics_placeholder.container():
                mc1, mc2, mc3 = st.columns(3)
                mc1.metric("Frame", f"{frame_count}/{total_frames}")
                mc2.metric("Con casco", total_helmets)
                mc3.metric("Sin casco", total_heads)

        cap.release()
        progress_bar.progress(1.0)

        render_alert("success", "Completado", "Procesamiento del video finalizado.")
        render_section_header("Resumen final del video")
        render_metrics({"helmet": total_helmets, "head": total_heads})

    else:
        render_empty_state(
            "Sin entrada",
            "Arrastra un video o haz clic en <strong>Browse files</strong> para comenzar",
        )


# ─── Modo: Webcam ─────────────────────────────────────────────────────────────
elif source_mode == "Webcam":
    render_alert(
        tipo="warning",
        title="Modo Webcam",
        message="Requiere acceso a la camara local. Streamlit debe ejecutarse en tu maquina.",
    )

    run_webcam = st.toggle("Activar webcam", value=False)

    if run_webcam:
        frame_placeholder = st.empty()
        metrics_placeholder = st.empty()
        stop_button = st.button("Detener webcam", type="primary")

        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            render_alert("danger", "Error", "No se pudo acceder a la webcam.")
            st.stop()

        while cap.isOpened() and not stop_button:
            ret, frame = cap.read()
            if not ret:
                break

            result = detect_video_frame(model, frame, confidence)

            annotated_rgb = cv2.cvtColor(result["annotated_image"], cv2.COLOR_BGR2RGB)
            frame_placeholder.image(annotated_rgb, channels="RGB", use_container_width=True)

            with metrics_placeholder.container():
                wc1, wc2 = st.columns(2)
                wc1.metric("Con casco", result["summary"]["helmet"])
                wc2.metric("Sin casco", result["summary"]["head"])

        cap.release()
    else:
        render_empty_state(
            "Webcam inactiva",
            "Activa el toggle de arriba para iniciar la camara en tiempo real",
        )

# ─── Footer ───────────────────────────────────────────────────────────────────
render_footer()
