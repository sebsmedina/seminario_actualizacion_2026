# spaces al inicio para que ZeroGPU intercepte las librerías de PyTorch 
# antes de que transformers las cargue en memoria
import spaces
import gradio as gr
from datetime import datetime, date
from transformers import pipeline

# Función para saludar y calcular la edad
def saludar_y_calcular_edad(nombre, fecha_nacimiento_str):
    if not nombre or not fecha_nacimiento_str:
        return "Por favor, completa todos los campos."
    
    try:
        # Convertir de texto a fecha (Formato: AAAA-MM-DD)
        fecha_nac = datetime.strptime(fecha_nacimiento_str, "%Y-%m-%d").date()
        hoy = date.today()

        # Cálculo exacto de la edad considerando mes y día
        edad = hoy.year - fecha_nac.year - ((hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day))

        if edad < 0:
            return "La fecha de nacimiento no puede ser en el futuro."

        return f"¡Hola, {nombre}! Tienes {edad} años."
    
    except ValueError:
        return "Por favor, ingresa la fecha en formato AAAA-MM-DD (ejemplo: 1995-08-25)."

# Cargar el modelo de análisis de sentimientos en español
analizador = pipeline(model="VerificadoProfesional/SaBERT-Spanish-Sentiment-Analysis")

# Función para analizar el sentimiento del texto:
@spaces.GPU
def analizar_sentimiento(texto):
    if not texto or not texto.strip():
        return "Por favor, ingresa un texto para analizar el sentimiento."

    # Analizar el sentimiento del texto
    resultado = analizador(texto)
    
    # Devolver el resultado como una cadena legible
    return f"Sentimiento: {resultado[0]['label']}, Confianza: {resultado[0]['score']:.2f}"

# Separar aplicaciones por pestañas
# Estructura con Blocks
with gr.Blocks() as demo:
    gr.Markdown("# Aplicaciones Clase N° 6 Seminario de actualización")
    with gr.Tab("Calculadora de edad"):
        gr.Markdown("Ingresa tu nombre y fecha de nacimiento para calcular tu edad.")
        nombre = gr.Textbox(label="Tu nombre", placeholder="Ej. Ana")
        fecha_nacimiento = gr.Textbox(
            label="Fecha de nacimiento", 
            placeholder="AAAA-MM-DD (ej. 2000-05-15)"
        )
        salida = gr.Textbox(label="Respuesta")
        boton = gr.Button("Calcular edad")

        # Se pasan ambos componentes como una lista en inputs
    boton.click(
        fn=saludar_y_calcular_edad, 
        inputs=[nombre, fecha_nacimiento], 
        outputs=salida
        )
    with gr.Tab("Análisis de Sentimientos"):
        gr.Markdown("Ingresa una frase corta que resuma cómo te sentiste en tu último cumpleaños.")
        texto_sentimiento = gr.Textbox(label="Texto para analizar", placeholder="Ej. Me sentí muy feliz.")
        salida_sentimiento = gr.Textbox(label="Resultado")
        boton_sentimiento = gr.Button("Analizar sentimiento")

        # Se pasan ambos componentes como una lista en inputs
    boton_sentimiento.click(
        fn=analizar_sentimiento,
        inputs=[texto_sentimiento],
        outputs=salida_sentimiento
    )

# Main
if __name__ == "__main__":
    demo.launch(share=True)