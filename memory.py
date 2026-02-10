from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_ollama import OllamaLLM
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

model=OllamaLLM(model="phi")

prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human","{input}")
]) 
chain = prompt | model

store={}
def get_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

chat = RunnableWithMessageHistory(
    chain,
    get_history,
    input_messages_key="input",
    history_messages_key="history",
)

chat.invoke({"input": "Hi"}, config={"configurable": {"session_id": "1"}})
print(chat.invoke({"input": "What did I say?"}, config={"configurable": {"session_id": "1"}}))
