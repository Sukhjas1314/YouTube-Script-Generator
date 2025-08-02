from langchain_community.chat_models import ChatOllama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_core.runnables import RunnableSequence
import streamlit as st

llm = ChatOllama(model="llama3")

prompt = PromptTemplate(
    input_variables=['topic'],
    template="""
    Write a full YouTube video script on the :'{topic}'.
    Make it informative, engaging and beginner-friendly.
    Include an intro, main content and conclusion.
    """
)
script_chain = prompt | llm

def generate_script(topic):
  return script_chain.invoke({"topic":topic}).content


# Stramlit UI support
st.title('🎬🎬 YouTube Script Generator 📃')
user_input = st.text_input('Enter a topic for your video 🎥: ')

# Create a simple app (or replace with your own script)
if user_input:
  script = generate_script(user_input)
  st.subheader('Generated script 📃: ')
  st.write(script)