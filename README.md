# 🏪 Checklist Madrugón — Gerente de Zona

Aplicación Streamlit para diligenciar y hacer seguimiento del Checklist Madrugón por tienda.

## 🚀 Desplegar en Streamlit Cloud (gratis)

### Paso 1 — Subir a GitHub
1. Crea un repositorio en [github.com](https://github.com) (puede ser privado).
2. Sube los archivos:
   - `app.py`
   - `requirements.txt`

### Paso 2 — Conectar con Streamlit Cloud
1. Ve a [share.streamlit.io](https://share.streamlit.io) e inicia sesión con tu cuenta de GitHub.
2. Haz clic en **"New app"**.
3. Selecciona tu repositorio y la rama (main/master).
4. En **"Main file path"** escribe: `app.py`
5. Haz clic en **"Deploy!"**

¡En menos de 2 minutos la app estará disponible con un enlace público!

## ✨ Funcionalidades

- **Apertura y Cierre** — Dos modos de checklist completos basados en el Excel original.
- **7 tiendas** — Américas, Hayuelos, Salitre, HSB, Galerías, Calle 116, Cedritos.
- **Secciones** — Mercadeo, Compras, Operaciones, Bodega, Sistemas.
- **Ítems críticos** — Marcados visualmente en rojo con indicador ⚑.
- **Métricas en tiempo real** — Contadores y barra de progreso actualizados al instante.
- **Resumen por sección** — Vista de avance por área.
- **Exportar** — Descarga en formato Excel (.xlsx) o CSV.

## 📁 Estructura
```
checklist_madrugon/
├── app.py            ← Aplicación principal
└── requirements.txt  ← Dependencias Python
```
