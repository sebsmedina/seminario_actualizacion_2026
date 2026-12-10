## Clase N° 9 - Exposición del Trabajo Práctico Integrador

#### 🧐 Qué se observó:
Cómo y por qué se planteó cada Trabajo Práctico. Conocer distintas maneras de publicar una app. Cómo cuidar las claves. Cómo encarar y qué hacer ante un error. Cómo elegir un modelo y el motivo por cual se seleccionó.

#### ✅ Qué se aprendió:
1. Sobre el README y el entorno:

- El README tiene que decir que hay que activar el entorno virtual ANTES de instalar el requirements.txt. Si no, las librerías se instalan en el Python global y quien quiera replicar el proyecto se encuentra con errores.

- *git subtree* permite publicar una sola carpeta del repo en otro lado. Un mismo repo puede tener más de un remoto: el código vive en GitHub y la carpeta del TP se publica en el Space de Hugging Face con:

```bash
git subtree push --prefix TP_Integrador space main.
```

2. Sobre dónde corre la app:

- Streamlit Community Cloud clona nuestro repo de GitHub y despliega desde ahí.

- Gradio con *share=True* usa nuestra PC como servidor y crea un túnel para que se pueda entrar desde afuera. El link es temporal: si se apaga la PC, se cae la app. Por eso **no es un deploy**.

- Render tiene límites en el plan gratuito: 512 MB de memoria y 0,1 CPU. Un modelo cuyos pesos superan esa memoria no entra.

- La interfaz y el modelo pueden ir en dos servicios distintos. La app en Render no carga el modelo: con *gradio_client* le consulta a un Space de Hugging Face que sí lo tiene. Todo Space de Gradio expone una API que se puede consumir desde otra app.

- *Cold start* y *PaaS*. La primera respuesta tarda más porque la plataforma tiene que levantar la app y cargar el modelo; las siguientes salen rápido. Render, Streamlit Cloud y Hugging Face Spaces son plataformas como servicio (PaaS): subimos el código y la plataforma se encarga del servidor.

3. Sobre las claves y secretos:

- El archivo **.env** es "un archivo donde escondo mis claves". Las claves van en **variables de entorno**, nunca escritas en el código.

- Si subimos una clave a GitHub, el sistema nos avisa y puede bloquear el push.

- Borrar la clave y hacer commit no alcanza: la clave sigue en el historial de commits. Lo correcto es revocarla y generar una nueva.

4. Sobre los errores **401** y **402**:

El **401** indica que el token falta, es inválido o no tiene permisos. El **402** indica que se agotaron los créditos gratuitos de inferencia de Hugging Face. Cada uno lo resolvió a su manera:

- Pasar de InferenceClient a pipeline, corriendo el modelo en el propio servidor (Spaces con ZeroGPU o Streamlit Cloud).

- Cambiar de arquitectura: de Render + InferenceClient a Spaces + pipeline.

- Separar interfaz y modelo con gradio_client o pagar créditos.

- **Documentar el error**: el mensaje y lo que se hizo para resolverlo.

5. Sobre la elección del modelo:

- Cada modelo de Hugging Face está entrenado para una tarea determinada y con un dataset de una estructura determinada. No cualquier modelo sirve para cualquier dato.

- La llamada tiene que coincidir con la tarea del modelo. Si el modelo es de *zero-shot classification*, hay que llamarlo con *zero_shot_classification* y sus candidate_labels, no con *text_classification*.

- El idioma del modelo se elige según el caso, y hay modelos multilingües.

- Especialista o generalista. Un modelo entrenado para una tarea puntual puede rendir mejor y pesar mucho menos que uno general: un modelo de OCR de 2 GB frente a uno generalista de 8,9 GB.

- Con una muestra muy chica no se puede asegurar si el modelo funciona bien o no. Con pocas frases, uno o dos aciertos de más o de menos cambian mucho el porcentaje.