"""
Módulo de detección de cascos de seguridad usando YOLOv8.
"""

from ultralytics import YOLO
from PIL import Image
import cv2
import numpy as np
from pathlib import Path


# Mapeo de clases del modelo
CLASS_NAMES = {
    0: "head",    # Cabeza sin casco
    1: "helmet",  # Cabeza con casco
}

# Colores para cada clase (BGR para OpenCV)
CLASS_COLORS = {
    "helmet": (0, 200, 0),    # Verde - seguro
    "head": (0, 0, 230),      # Rojo - sin casco
}

# Etiquetas en español para la interfaz
CLASS_LABELS_ES = {
    "helmet": "Casco detectado",
    "head": "Sin casco",
}


def load_model(model_path: str) -> YOLO:
    """Carga el modelo YOLO desde un archivo .pt."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(f"No se encontró el modelo en: {model_path}")
    return YOLO(str(path))


def detect_image(model: YOLO, image: np.ndarray, confidence: float = 0.5) -> dict:
    """
    Ejecuta la detección sobre una imagen.

    Args:
        model: Modelo YOLO cargado.
        image: Imagen como array de numpy (BGR o RGB).
        confidence: Umbral de confianza mínimo.

    Returns:
        dict con:
            - annotated_image: Imagen con las anotaciones dibujadas.
            - detections: Lista de detecciones individuales.
            - summary: Resumen de conteos por clase.
    """
    results = model.predict(source=image, conf=confidence, verbose=False)
    result = results[0]

    # Copiar imagen para anotar
    annotated = image.copy()
    detections = []

    # Conteo por clase
    summary = {"helmet": 0, "head": 0}

    for box in result.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

        class_name = CLASS_NAMES.get(cls_id, f"clase_{cls_id}")
        color = CLASS_COLORS.get(class_name, (128, 128, 128))

        # Dibujar bounding box
        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)

        # Etiqueta con confianza
        label = f"{class_name} {conf:.0%}"
        (tw, th), _ = cv2.getTextSize(
            label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1
        )
        cv2.rectangle(annotated, (x1, y1 - th - 10), (x1 + tw, y1), color, -1)
        cv2.putText(
            annotated, label, (x1, y1 - 5),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA,
        )

        detections.append({
            "class": class_name,
            "confidence": conf,
            "bbox": (x1, y1, x2, y2),
        })

        if class_name in summary:
            summary[class_name] += 1

    return {
        "annotated_image": annotated,
        "detections": detections,
        "summary": summary,
    }


def detect_video_frame(model: YOLO, frame: np.ndarray, confidence: float = 0.5) -> dict:
    """Wrapper de detect_image para cuadros de video."""
    return detect_image(model, frame, confidence)
