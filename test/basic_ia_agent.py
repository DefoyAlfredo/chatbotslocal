from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM


llm = OllamaLLM(model="mistral:7b")

# inicializar la memoria
chat_history = ChatMessageHistory() #historias de converzacion de la IA

#Define AI chat prmonth

prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template = "Previous conversation: {chat_history}\nUser: {question}\nAI:"
)
#function to run AI chat With memory
def run_chain(question):
    # Retrieve chat history manually
    
    chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])
    # Run the AI response generation 
    response = llm.invoke(prompt.format(chat_history=chat_history_text, question=question))
    
    #Store new user input and AI response in memory
    chat_history.add_user_message(question)
    chat_history.add_ai_message(response)
    return response

# Interactive CLI Chatbot 
print("\n ☺. AI Chatbot with Memory")
print("Type 'exit'  stop.")

while True:
    user_input = input("\n★. You: ")
    if user_input.lower() == "exit":
        print("\n # Hasta pronto")
        break
    ai_response = run_chain(user_input)
    print(f"\n AI: {ai_response}")
    

#from langchain_ollama import OllamaLLM
# load IA model ollama
#llm = OllamaLLM(model="mistral:7b")
#print("\n Binevenido al Agente de IA. ")

#while True:
#    question = input("Haz una pregunta (o escrive 'exit' to stop): ")
#if question.lower() == 'exit':
#        print("Adios")
#        break
#    response = llm.invoke(question)
#    print("\n AI Response: ", response)
    