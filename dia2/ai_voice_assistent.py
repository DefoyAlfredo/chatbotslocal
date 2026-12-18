import speech_recognition as sr
import pyttsx3
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM
# Load IA Model 

llm = OllamaLLM(model="mistral:7b") #Aqui colocamos el modelo de IA

#Initialize Memory (langChain v 1.0.+)
chat_history = ChatMessageHistory()

#Initialize Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty("rate", 160) #Adjust speaking speed

#Speech Recognition
recognizer = sr.Recognizer()

#Function to Speak
def speak(text):
    import pyttsx3

    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 160)

        print(f"LEYENDO: {text}")

        engine.say(str(text))
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print("Error de voz:", e)
        
#Function to listen 
def listen():
    with sr.Microphone() as source:
        print("\n Listen...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
       query = recognizer.recognize_google(audio, language="es-AR")
       print(f" you said: {query}")
       return query.lower()
    except sr.UnknownValueError:
       print(" Sorry, I couldn't understand. Try again!")
       return ""
    except sr.RequestError:
       print(" Speech Recognition Service Unavailable")
       return ""

# AI Chat Prompt
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="Previous conversation: {chat_history}\nUser: {question}\nAI:"
)

#Finction to Process AI Responses
def run_chain(question):

    print("RUN_CHAIN INICIO")

    chat_history_text = "\n".join(
        [f"{msg.type.capitalize()}: {msg.content}"
         for msg in chat_history.messages]
    )

    prompt_text = prompt.format(
        chat_history=chat_history_text,
        question=question
    )

    print("PROMPT GENERADO")

    response = llm.invoke(prompt_text)

    print("RESPUESTA RECIBIDA")

    chat_history.add_user_message(question)
    chat_history.add_ai_message(response)

    return response
#main Loop
speak("Hola como puedo ayudarte hoy?")
while True:
    query = listen()

    if "exit" in query or "stop" in query:
        speak("adios que tengas un gran dia.")
        break

    if query:
        response = run_chain(query)

        print("TIPO:", type(response))
        print("RESPUESTA:", repr(response))

        speak(str(response))