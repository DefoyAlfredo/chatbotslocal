import streamlit as st
import speech_recognition as sr
import pyttsx3

from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# =========================
# CONFIGURACION IA
# =========================

MODEL_NAME = "mistral:7b"

llm = OllamaLLM(model=MODEL_NAME)

# =========================
# MEMORIA CHAT
# =========================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()

chat_history = st.session_state.chat_history

# =========================
# MOTOR DE VOZ
# =========================

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 160)
        engine.say(str(text))
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        st.error(f"Error de voz: {e}")

# =========================
# ESCUCHA MICROFONO
# =========================

def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        st.info("🎤 Escuchando...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        audio = recognizer.listen(
            source,
            timeout=20,
            phrase_time_limit=120
        )

    try:

        text = recognizer.recognize_google(
            audio,
            language="es-AR"
        )

        return text.lower()

    except sr.UnknownValueError:
        return ""

    except Exception as e:
        st.error(str(e))
        return ""

# =========================
# PROMPT
# =========================

prompt = PromptTemplate(
    input_variables=[
        "chat_history",
        "question"
    ],
    template="""
Conversación previa:

{chat_history}

Usuario:
{question}

Asistente:
"""
)

# =========================
# PROCESAMIENTO IA
# =========================

def run_chain(question):

    history_text = "\n".join(
        [
            f"{msg.type}: {msg.content}"
            for msg in chat_history.messages
        ]
    )

    prompt_text = prompt.format(
        chat_history=history_text,
        question=question
    )

    response = llm.invoke(prompt_text)

    chat_history.add_user_message(question)
    chat_history.add_ai_message(response)

    return response

# =========================
# INTERFAZ WEB
# =========================

st.set_page_config(
    page_title="Agente IA Voz",
    page_icon="🎤",
    layout="wide"
)

st.title("🎤 Agente IA con Voz")
st.write("Ollama + LangChain + Streamlit")

col1, col2 = st.columns(2)

with col1:

    if st.button("🎤 Iniciar Escucha"):

        pregunta = listen()

        if pregunta:

            st.success(f"Usuario: {pregunta}")

            respuesta = run_chain(pregunta)

            st.markdown("### 🤖 Respuesta")

            st.write(respuesta)

            speak(respuesta)

with col2:

    if st.button("🗑 Limpiar Conversación"):

        st.session_state.chat_history = ChatMessageHistory()

        st.success("Memoria eliminada")

st.divider()

st.subheader("💬 Historial")

for msg in chat_history.messages:

    if msg.type == "human":

        st.chat_message("user").write(msg.content)

    else:

        st.chat_message("assistant").write(msg.content)