from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain.memory import ConversationBufferMemory

#import streamlit as st

#st.title("Ollama Phi Chatbot")

llm = OllamaLLM(model="phi")

"""#prompt = PromptTemplate.from_template("Answer this: {q}")
#chain = prompt | llm | StrOutputParser()

#q = st.text_input("Ask")

#if st.button("Ask"):
 #   if q:
  #      st.write(chain.invoke({"q": q}))
result=chain.invoke({"q":"Sorting"})
print(result)"""

parser=JsonOutputParser()

prompt=PromptTemplate(
    template="Give details about {model} in JSON.\n{format_instructions}",
    input_variables=["model"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)
chain=prompt | llm | parser
result=chain.invoke({"model":"phi"})
print(result)