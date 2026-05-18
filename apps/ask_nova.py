from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

llm = ChatGroq(model='llama-3.3-70b-versatile', streaming=True)

st.title("Ask Nova 🤖")
st.markdown("Ask Nova anything! Type your question below and hit Enter.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message['role']
    content = message['content']

    st.chat_message(role).markdown(content)

history = []

query = st.chat_input("Ask Nova about anything...")

if query:
    st.session_state.messages.append({'role': 'user', 'content': query})
    history.append(
        {'role': 'user', 'content': query}
    )
    st.chat_message("user").write(query)

    history = history[-3:]

    with st.spinner("Nova is thinking..."):
        response = llm.invoke(query)
    
    history.append(
        {'role': 'model', 'content': response.content}
    )
    st.chat_message("assistant").write(response.content)
    st.session_state.messages.append({
        'role': 'ai',
        'content': response.content
    })