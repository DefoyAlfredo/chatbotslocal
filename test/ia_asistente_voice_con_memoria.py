import json
import os
import speech_recognition as sr
import pyttsx3

from langchain_ollama import OllamaLLM
MEMORY_FILE = "memoria_chat.json"


MEMORY_FILE = "memoria_chat.json"


def cargar_memoria():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except:
            return []

    return []


def guardar_memoria(chat_history):
    with open(MEMORY_FILE, "w", encoding="utf-8") as archivo:
        json.dump(
            chat_history,
            archivo,
            ensure_ascii=False,
            indent=4
        )


# Cargar memoria al iniciar
chat_history = cargar_memoria()
# ==========================
# CONFIGURACION
# ==========================

MODEL_NAME = "mistral:7b"

# Modelo IA
llm = OllamaLLM(model=MODEL_NAME)

# Reconocimiento de voz
recognizer = sr.Recognizer()

# Historial de conversación
chat_history = []

# ==========================
# VOZ
# ==========================

def speak(text):
    try:
        engine = pyttsx3.init()

        engine.setProperty("rate", 160)

        voices = engine.getProperty("voices")

        if voices:
            engine.setProperty("voice", voices[0].id)

        text = str(text).replace("\n", " ").strip()

        print(f"\nLEYENDO: {text}")

        engine.say(text)
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print(f"Error de voz: {e}")

# ==========================
# ESCUCHAR MICROFONO
# ==========================

def listen():
    try:
        with sr.Microphone() as source:

            print("\nEscuchando...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=20,
                phrase_time_limit=120
            )

        query = recognizer.recognize_google(
            audio,
            language="es-AR"
        )

        print(f"Escuché: {query}")

        return query.lower()
    except sr.WaitTimeoutError:
        print("Tiempo de espera agotado.")
        return ""
    except sr.UnknownValueError:
        print("No pude entender lo que dijiste.")
        return ""

    except sr.RequestError as e:
        print(f"Error del servicio: {e}")
        return ""

    except Exception as e:
        print(f"Error inesperado: {e}")
        return ""

# ==========================
# IA + MEMORIA
# ==========================

def run_chain(question):
    global chat_history

    try:

        chat_history.append(
            f"Usuario: {question}"
        )

        # Mantener últimas 10 interacciones
        if len(chat_history) > 20:
            chat_history = chat_history[-20:]

        contexto = "\n".join(chat_history)

        prompt = f"""
Eres un asistente de inteligencia artificial útil y amigable.

Historial de conversación:

{contexto}

Usuario: {question}

Asistente:
"""

        print("\nENVIANDO A OLLAMA...")

        response = llm.invoke(prompt)

        response = str(response).strip()

        print("RESPUESTA RECIBIDA")

        chat_history.append(
            f"Asistente: {response}"
        )
        guardar_memoria(chat_history)

        return response

    except Exception as e:

        print(f"Error consultando Ollama: {e}")

        return (
            "Lo siento, ocurrió un error al "
            "procesar la consulta."
        )

# ==========================
# PROGRAMA PRINCIPAL
# ==========================

def main():

    print("================================")
    print("ASISTENTE IA INICIADO")
    print(f"MODELO: {MODEL_NAME}")
    print("================================")

    speak("Hola. ¿Cómo puedo ayudarte hoy?")

    while True:

        query = listen()

        if not query:
            continue

        # Limpiar memoria
        if "borrar memoria" in query:
        
            chat_history.clear()
        
            print("Memoria eliminada.")
        
            speak("He borrado la memoria de la conversación.")
        
            continue

        # Consultar cantidad de mensajes
        if "cuanto recuerdas" in query:

            cantidad = len(chat_history)

            speak(
                f"Tengo almacenados {cantidad} mensajes."
            )

            continue

        # Salir
        if (
            "salir" in query
            or "cerrar" in query
            or "adiós" in query
            or "adios" in query
            or "exit" in query
            or "stop" in query
        ):

            speak("Adiós. Que tengas un excelente día.")

            break

        # Consultar IA
        response = run_chain(query)

        print("\n==================================================")
        print("RESPUESTA DE IA:")
        print(response)
        print("==================================================")

        speak(response)


# ==========================
# INICIO
# ==========================

if __name__ == "__main__":
    main()