

https://github.com/user-attachments/assets/3c6eccc8-5edf-4c50-8ce4-0c91ec2e706f

# 🎤 Agente IA con Voz (Ollama + LangChain + Streamlit)

Este proyecto es una aplicación web interactiva desarrollada con **Strepamlit** que funciona como un asistente virtual controlado por voz. Utiliza **Ollama** para ejecutar un modelo de lenguaje local (`mistral:7b`), **LangChain** para la gestión del prompt y el historial de conversación, y librerías de reconocimiento y síntesis de voz para una experiencia manos libres.

## ✨ Características principales

* **Interacción por voz:** Escucha a través del micrófono y transcribe el audio usando el motor de reconocimiento de Google (configurado para español de Argentina: `es-AR`).
* **Respuestas habladas (TTS):** Utiliza `pyttsx3` para leer en voz alta las respuestas generadas por la IA.
* **IA 100% local:** Se conecta a Ollama ejecutando el modelo `mistral:7b`, lo que garantiza privacidad y cero costos de API en el procesamiento de texto.
* **Memoria de conversación:** Mantiene el contexto del chat durante la sesión usando `ChatMessageHistory` de LangChain.
* **Interfaz web intuitiva:** Panel limpio en Streamlit con botones para iniciar la escucha, limpiar la memoria y visualizar el historial en formato de chat.

---

## 📋 Requisitos previos

Antes de instalar las dependencias de Python, asegurate de tener instalado:

1. **Python 3.9+**
2. **Ollama** instalado y en ejecución en tu sistema.
3. El modelo **Mistral 7B** descargado en Ollama. Para descargarlo, ejecutá en tu terminal:
   ```bash
   ollama pull mistral:7b
   ```
4. **Micrófono** configurado y con permisos habilitados en tu sistema operativo.

> **Nota sobre PyAudio:** La librería `SpeechRecognition` requiere `PyAudio` para capturar audio desde el micrófono. En algunos sistemas operativos puede requerir librerías del sistema (como `portaudio` en Linux/macOS).

---

## 🚀 Instalación

1. Cloná o descargá este repositorio en tu computadora.
2. (Opcional pero recomendado) Creá y activá un entorno virtual:
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```
3. Instalá las dependencias necesarias:
   ```bash
   pip install streamlit SpeechRecognition pyttsx3 langchain-community langchain-core langchain-ollama pyaudio
   ```

---

## ▶️ Uso

1. Verificá que el servicio de **Ollama** esté corriendo en segundo plano.
2. Ejecutá la aplicación de Streamlit desde la terminal:
   ```bash
   streamlit run ia_asistent_ui_web.py
   ```
3. Se abrirá automáticamente una pestaña en tu navegador (generalmente en `http://localhost:8501`).
4. Hacé clic en **"🎤 Iniciar Escucha"**, hablá por tu micrófono y esperá la respuesta escrita y en voz alta del asistente.
5. Si querés reiniciar el contexto de la charla, presioná **"🗑 Limpiar Conversación"**.

---

## ⚙️ Configuración

Podés personalizar fácilmente el comportamiento editando las variables al inicio de `ia_asistent_ui_web.py`:

* **Modelo de IA:** Cambiá `MODEL_NAME = "mistral:7b"` por cualquier otro modelo que tengas descargado en Ollama (por ejemplo, `llama3`, `gemma2`, etc.).
* **Idioma de reconocimiento:** En la función `listen()`, podés modificar `language="es-AR"` por otro código de idioma/región (ej. `es-ES`, `es-MX`, `en-US`).
* **Velocidad de la voz:** En la función `speak()`, ajustá `engine.setProperty("rate", 160)` para hacer que la voz hable más rápido o más lento.
* **Tiempos de escucha:** En `recognizer.listen(source, timeout=20, phrase_time_limit=120)` podés ajustar el tiempo máximo de espera y la duración máxima de la frase.

---

## 🛠️ Solución de problemas comunes

* **Error con `PyAudio` al instalar en Windows:** Si `pip install pyaudio` falla, asegurate de tener una versión compatible de Python o instalalo usando un binario precompilado. En Linux, instalá primero `sudo apt-get install portaudio19-dev python3-pyaudio`.
* **El reconocimiento de voz no responde:** Verificá tu conexión a internet, ya que `recognize_google` utiliza el servicio en la nube de Google para convertir el audio en texto.
* **Ollama no responde:** Asegurate de que el servidor local de Ollama esté activo (`ollama serve`) y que el modelo `mistral:7b` esté descargado correctamente (`ollama list`).



![alt text](image.png)

https://github.com/user-attachments/assets/7d422dbf-07fb-472b-8959-525949db7d07
<img width="1919" height="889" alt="image-1" src="https://github.com/user-attachments/assets/c4b97871-0912-4daf-8a47-ccbba37beaeb" />

