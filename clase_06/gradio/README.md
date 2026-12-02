---
title: Clase 06 Seminario Actualizacion 2026
emoji: 👁
colorFrom: red
colorTo: yellow
sdk: gradio
sdk_version: 6.33.0
python_version: '3.12'
app_file: app.py
pinned: false
license: mit
short_description: Clase 6 Seminaario Actualizacion 2026
---

## Clase N° 6 - Consumir un modelo de IA por API.

#### 📝 Información sobre el respositorio
Éste repositorio corresponde a lo trabajado en la clase 6 de la materia "Seminario de Actualización" del año 2026 en el IFTS N° 18. El objetivo principal es agregarle una funcionalidad adicional a la aplicación desarrollada en la clase 4 de la misma cursada (alojada en este mismo perfil), consumiendo un modelo de IA alojado en el sitio Hugging Face.

#### 🎯 Objetivos:
Saber que son **pipeline()** (función de la librería **transformers** de Hugging Face) e **InferenceClient()** (una clase de la librería de Hugging Face Hub). Cómo utilizarlos. Saber dónde corre el modelo que se utiliza y qué se puede hacer con él.

#### 📂 Contenido de esta Carpeta
| Nombre del archivo | Descripción |
|---|---|
| `app.py` | Contiene el código de una pequeña app en Gradio|
| `README.md` | Información sobre la app y su repositorio|
| `requirements.txt` | Archivo de texto con las librerías necesarias para el entorno virtual |

#### ⚙️ Requisitos Previos
- Cuenta en Hugging Face para utilizar HF Spaces
- Python 3.8 o superior
- Librerías: ver *requirements.txt*

#### ✅ Pasos (si es la primera vez en utilizar HF)

1. Generar un usuario y una cuenta en https://huggingface.co/

Hugging Face brinda **Spaces**, una herramienta gratuita que permite alojar, probar y compartir aplicaciones web interactivas de inteligencia artificial y aprendizaje automático.

2. Clonar a computadora (local):

```bash
git clone https://huggingface.co/spaces/sebsmedina/clase_06_seminario_actualizacion_2026
cd clase_06_seminario_actualizacion_2026
pip install -r requirements.txt
python app.py
```
3. Duplicar en cuenta de Hugging Face:

- Desde la web: hacer clic en el menú de tres puntos (arriba a la derecha) y seleccionar **Duplicate this Space**. Elegir el propietario, el nombre y si será público o privado.

- Con Python (huggingface_hub):
```python
from huggingface_hub import duplicate_repo

duplicate_repo("usuario/nombre-del-space", repo_type="space", private=False)
```

#### 📝 Funciones:
Ésta aplicación posee dos funciones:

1. La aplicación solicita nombre y fecha de nacimiento al usuario, devolviendo un saludo y la edad del usuario calculada.

2. Un modelo de análisis de sentimientos en español que analiza una frase corta solicitada al usuario. Link del modelo utilizado: https://huggingface.co/VerificadoProfesional/SaBERT-Spanish-Sentiment-Analysis

#### 🤖 Funcionamiento:
Para la construcción de ésta aplicación se utilizó la función **pipeline()**, alojando el código y el modelo en HF Spaces.

#### 👥 Autor/es:
- Angel Sebastián Medina, alumno del IFTS N° 18

#### 📄 Licencia:
Este proyecto es de uso educativo para la asignatura Seminario de Actualización.