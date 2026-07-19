import os
import streamlit as st

from src.lector_documentos import leer_word
from src.vectorstore import crear_vectorstore, cargar_vectorstore
from src.chatbot import crear_chat, generar_respuesta


st.set_page_config(
    page_title="ClimaBot AI",
    page_icon="🤖"
)

st.title("🤖 ClimaBot AI")
st.write("Tu asistente inteligente de climatización.")

st.info(
    """
Podés preguntarme sobre:

- Garantías.
- Instalaciones.
- Mantenimientos.
- Servicios técnicos.
    """
)

if st.button("🗑️ Nueva conversación"):

    st.session_state.messages = []

    st.rerun()


# Cargar el vectorstore

if os.path.exists("vectorstore/index.faiss"):

    vectorstore = cargar_vectorstore()

else:

    documentos = leer_word()

    vectorstore = crear_vectorstore(documentos)


retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

llm = crear_chat()


# Historial de mensajes

if "messages" not in st.session_state:
    st.session_state.messages = []


# Mostrar mensajes anteriores

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Caja de texto estilo ChatGPT

pregunta = st.chat_input(
    "Escribí tu pregunta..."
)


# Procesar la pregunta

if pregunta:

    # Mostrar la pregunta del usuario

    st.session_state.messages.append(
        {
            "role": "user",
            "content": pregunta
        }
    )

    with st.chat_message("user"):
        st.markdown(pregunta)

    # Buscar documentos relevantes

    documentos_encontrados = retriever.invoke(
        pregunta
    )

    # Generar respuesta

    respuesta = generar_respuesta(
        llm,
        documentos_encontrados,
        pregunta
    )

    # Mostrar respuesta del bot

    with st.chat_message("assistant"):

        st.markdown(respuesta)

        st.markdown("### 📄 Fuentes")

        for doc in documentos_encontrados:
            st.write("- " + doc.metadata["source"])

    # Guardar la respuesta en el historial

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": respuesta
        }
    )