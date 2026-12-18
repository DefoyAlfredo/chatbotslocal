import speech_recognition as sr
import pyttsx3

from langchain_ollama import OllamaLLM

# Modelo IA
llm = OllamaLLM(model="mistral:7b")

# Reconocimiento de voz
recognizer = sr.Recognizer()


def speak(text):
    """Convierte texto a voz"""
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


def listen():
    """Escucha el micrófono y devuelve el texto"""

    with sr.Microphone() as source:
        print("\nListen...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(
            audio,
            language="es-AR"
        )

        print(f"you said: {query}")

        return query.lower()

    except sr.UnknownValueError:
        print("No pude entender lo que dijiste.")
        return ""

    except sr.RequestError as e:
        print(f"Error del servicio de reconocimiento: {e}")
        return ""


def run_chain(question):
    """Consulta al modelo IA"""

    try:
        print("ENVIANDO A OLLAMA...")

        response = llm.invoke(question)

        print("RESPUESTA RECIBIDA")

        return str(response)

    except Exception as e:
        print(f"Error al consultar Ollama: {e}")

        return (
            "Lo siento, ocurrió un error al consultar "
            "el modelo de inteligencia artificial."
        )


def main():

    print("Asistente iniciado.")

    speak("Hola. ¿Cómo puedo ayudarte hoy?")

    while True:

        query = listen()

        if not query:
            continue

        if (
            "salir" in query
            or "adiós" in query
            or "adios" in query
            or "exit" in query
            or "stop" in query
        ):
            speak("Adiós. Que tengas un gran día.")
            break

        response = run_chain(query)

        print("\nRespuesta de IA:")
        print(response)

        speak(response)


if __name__ == "__main__":
    main()