## Clase N° 6 - Consumir un modelo de IA por API

#### 🎯 Objetivos:
Saber que son **pipeline()** (función de la librería **transformers** de Hugging Face) e **InferenceClient()** (una clase de la librería de Hugging Face Hub). Cómo utilizarlos. Saber dónde corre el modelo que se utiliza y qué se puede hacer con él.

#### 📂 Contenido de esta Carpeta

```text
└── Clase_06/
       ├── gradio/
       │       ├── gradio
       │       ├── .gitatributtes 
       │       ├── app.py
       │       ├── requirements.txt
       │       └── README.md  
       └── streamlit/
               ├── app.py
               ├── requirements.txt
               └── README.md
```

#### ⚙️ Requisitos Previos
- Poseer el código de la aplicación para ser desplagada tanto por Hugging Face Spaces (con la interfaz en Gradio) y en Streamlit Community Cloud.
- Separar los contenidos en carpetas distintas para ambos despliegues.

#### 🚀 Links:
- App en Hugging Face Spaces:
https://huggingface.co/spaces/sebsmedina/clase_06_seminario_actualizacion_2026
- Streamlit en Community Cloud: https://seminarioactualizacion2026-clase-06.streamlit.app/

#### ✅ ¿Qué hacen mis aplicaciones?
Poseen dos funciones:
1. A partir del ingreso por parte del usuario de la fecha de nacimiento, calculan la edad del mismo.

2. Utilizando un modelo de IA alojado en Hugging Face Models, analiza una frase corta solicitada al usuario.

#### 🧠 ¿Cómo se publicaron ambas aplicaciones?

- Gradio App en Hugging Face Spaces
Root Directory: 
https://huggingface.co/spaces/sebsmedina/clase_06_seminario_actualizacion_2026/tree/main

Para replicar el repositorio:
```bash
git clone https://huggingface.co/spaces/sebsmedina/clase_06_seminario_actualizacion_2026
cd clase_06_seminario_actualizacion_2026
pip install -r requirements.txt
python app.py
```

- Streamlit App en GitHub:
Root Directory:
https://github.com/sebsmedina/seminario_actualizacion_2026/tree/main/clase_06/streamlit

Para replicar el repositorio:
```bash
# Clonar repositorio
git clone https://github.com/sebsmedina/seminario_actualizacion_2026/clase_06/streamlit/
cd clase_03/streamlit     # en repositorio local
```