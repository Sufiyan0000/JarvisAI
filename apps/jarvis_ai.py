from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langchain_core.messages import SystemMessage

llm = ChatGroq(model='llama-3.3-70b-versatile')

search = GoogleSerperAPIWrapper()
agent = create_agent(
    model= llm,
    tools = [search.run]
)

st.title("Welcome to JarvisAI...🤖")
st.markdown('Your AI assisstant..')

# Chat history
if 'messages' not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message['role']
    content = message['content']

    st.chat_message(role).markdown(content)

query = st.chat_input("Ask anything JarvisAI...")


if query:
    st.chat_message('user').write(query)
    st.session_state.messages.append({'role': 'user', 'content': query})

    history = st.session_state.messages[-3:]

    with st.spinner('Jarvis is thinking...⚡'):
        res = llm.invoke(history)
        st.chat_message('ai').write(res.content)

    st.session_state.messages.append({'role': 'ai', 'content': res.content})