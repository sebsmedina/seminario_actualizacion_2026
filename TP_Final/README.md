## Trabajo Práctico Final - Predictor de Ganancias

App de predicción de ingresos por publicidad en distintos medios, basado en un modelo de Regresión Lineal, correspondiente al Trabjao Práctico Final de la materia **Seminario de Actualización** de la Tecnicatura en Ciencia de Datos e IA del IFTS N° 18. La construcción del mismo será mostrada en clase mediante una presentación, junto a un informe realizado en PDF y el notebook de Jupyter donde se entrena el modelo y se detallan las decisiones llevadas a cabo por el alumno. 

### 🤖 Entrenamiento del modelo

El mismo fue entrenado utilizando la librería *sickit-learn* y exportado en formato *.joblib*. 

### 🧩 Componentes de la aplicación

- Backend: en lenguaje Python. Modelo de Regresión Lineal entrenado con **scikit-learn** y **FastAPI** como framework de API.
- Frontend: desarrollado en HTML, CSS y JavaScript.

### 🌎 Despliegue en línea:

- Despliegue del backend de la aplicación en **Render**.

**Build Command:** `pip install -r requirements.txt`
**Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

- Despliegue del frontend en **GitHub Pages**.

### 👨‍💻 Links de la aplicación:

- Backend - API en **Render** (`/health`):
https://seminario-2026-proyecto-integrador-tp.onrender.com/

- Frontend en **GitHub Pages**:
https://sebsmedina.github.io/
