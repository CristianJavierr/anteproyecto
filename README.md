# ⛑️ Detector de Cascos de Seguridad

Sistema de detección de cascos de seguridad en tiempo real usando **YOLOv8** y **Streamlit**.

## 📋 Requisitos Previos

- Python 3.9+
- Archivo del modelo entrenado (`.pt`)

## 🚀 Instalación

```bash
# 1. Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # macOS/Linux

# 2. Instalar dependencias
pip install -r requirements.txt
```

## 📁 Estructura del Proyecto

```
anteproyecto/
├── app.py                 # Interfaz principal de Streamlit
├── utils/
│   ├── __init__.py
│   └── detector.py        # Lógica de detección YOLO
├── model/
│   └── best.pt            # ⬅️ Coloca tu modelo aquí
├── data/                   # Datos de prueba (imágenes/videos)
├── assets/                 # Recursos estáticos
├── requirements.txt
└── README.md
```

## ▶️ Ejecución

```bash
streamlit run app.py
```

Se abrirá automáticamente en `http://localhost:8501`.

## 🔧 Uso

1. **Coloca tu modelo** `.pt` dentro de la carpeta `model/`.
2. **Ejecuta** la aplicación con `streamlit run app.py`.
3. **Selecciona** el modo de entrada en la barra lateral:
   - **📷 Imagen:** Sube una imagen para analizar.
   - **🎥 Video:** Sube un video para procesar frame a frame.
   - **📹 Webcam:** Detección en tiempo real con la cámara.
4. **Ajusta** el umbral de confianza según necesites.

## 🏷️ Clases del Modelo

| Clase    | Descripción              | Color  |
|----------|--------------------------|--------|
| `helmet` | Cabeza con casco         | 🟢 Verde |
| `head`   | Cabeza sin casco         | 🔴 Rojo  |

## 📝 Notas

- Si tu modelo tiene clases diferentes, edita el mapeo `CLASS_NAMES` en `utils/detector.py`.
- El modo webcam solo funciona cuando Streamlit se ejecuta localmente.
