import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty('voices')

for voice in voices:
    print(voice.id)

engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 160)

engine.say("Hola, esta es una prueba.")
engine.runAndWait()


def run_chain(question):
    # Retrive past chat history manually
    chat_history_text = "\n".join(
        [f"{msg.type.capitalize()}: {msg.content}"
         for msg in chat_history.messages]
    )
    #Run AI response generation
    response = llm.invoke(
    prompt.format(
        chat_history=chat_history_text,
        question=question
    )
)