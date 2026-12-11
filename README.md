## 🧠 Seminario de Actualización 2026 - Construcción de Proyecto Integrador

### 📋 Descripción del Proyecto

Este repositorio reúne la cursada de la materia "Seminario de Actualización" en el 2do cuatrimestre del año 2026, donde se explora el desarrollo de aplicaciones basadas en modelos de Machine Learning, desde la preparación de datos hasta su puesta en línea como servicio accesible públicamente.

### 🎯 Objetivo final

Contar con una aplicación web funcional que reciba entradas del usuario, ejecute el modelo entrenado y devuelva predicciones en tiempo real.

### 🛠️ Requisitos Previos y Tecnologías Utilizadas
- Lenguaje: Python 3.13
- Bibliotecas: gradio, streamlit, spaces, pandas, numpy, scikit-learn, matplotlib, seaborn
- Frameworks de despliegue: Gradio / Streamlit
- Plataforma de despliegue: HuggingFace / Render
- Control de versiones: Git + GitHub

### 💻 Instalación y Uso Local

```bash
# Clonar repositorio
git clone https://github.com/sebsmedina/seminario_2026_proyecto_integrador
cd seminario_2026_proyecto_integrador

# Instalar dependencias
pip install -r requirements.txt

# Correr aplicación
python app.py
```

### 📁 Estructura de la cursada:

```text
├── Clase_02/
│       ├── app.py
│       ├── requirements.txt
│       └── README.md
├── Clase_03/
│       └── README.md
├── Clase_04/
│       ├── app.py
│       ├── requirements.txt
│       └── README.md
├── Clase_05/
│       ├── gradio/
│       │       ├── .gradio
│       │       ├── app.py
│       │       └── README.md  
│       ├── streamlit/
│       │       ├── app.py
│       │       ├── requirements.txt
│       │       └── README.md
│       └── README.md
├── Clase_06/
│       ├── gradio/
│       │       ├── app.py
│       │       ├── requirements.txt
│       │       └── README.md  
│       ├── streamlit/
│       │       ├── app.py
│       │       ├── requirements.txt
│       │       └── README.md
│       └── README.md
├── Clase_08/
│       └── README.md
├── Clase_09/
│       └── README.md
├── Clase_10/
│       ├── Notebook_Camino_Entrenamiento.ipynb
│       ├── requirements.txt
│       └── README.md
├── Clase_12/
│       └── README.md
├── TP_Integrador/
│           ├── .gradio/
│           ├── app.py
│           ├── README.md
│           ├── TP_Medina_Angel_Sebastian.pdf
│           ├── TP_Medina_Angel_Sebastian.pptx
│           └── TP_Medina_AngelS.ipynb
├── TP_Final/
│       ├── app/
│       │    ├── backend/
│       │    │      ├── modelos/
│       │    │      │       └── modelo.joblib
│       │    │      ├── rutas/
│       │    │      │     └── prediccion.py
│       │    │      ├── main.py
│       │    │      ├── prediccion.py
│       │    │      └── requirements.txt
│       │    └── frontend/
│       │           ├── cliente.js
│       │           ├── index.html
│       │           ├── README.md
│       │           ├── requirements.txt
│       │           ├── TP_Medina_Angel_Sebastian.pdf
│       │           ├── TP_Medina_Angel_Sebastian.pptx
│       │           └── TP_Medina_Angel_Sebastian.ipynb
│       └── notebook/
│              ├── modelo/
│              │     └── modelo.joblib
│              └── entrenamiento.ipynb
├── .gitattributes
├── .gitignore
├── index.html
├── README.md
├── requirements.txt
└── style.css
```

👥 Autores
- Angel Sebastián Medina, alumno del IFTS N° 18

📄 Licencia

Este proyecto es de uso educativo para la asignatura Seminario de Actualización.