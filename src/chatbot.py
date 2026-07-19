from langchain_google_genai import ChatGoogleGenerativeAI

from src.config import GOOGLE_API_KEY


def crear_chat():

    llm = ChatGoogleGenerativeAI(
        model="gemini-flash-latest",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    return llm


def generar_respuesta(llm, documentos, pregunta):

    contexto = "\n\n".join(
        [doc.page_content for doc in documentos]
    )

    prompt = f"""
Sos ClimaBot AI, un asistente especializado en climatización.

Respondé únicamente utilizando la información proporcionada.

Si la respuesta no está en los documentos, decí:

"No encontré esa información en la documentación."

Documentación:

{contexto}

Pregunta:

{pregunta}
"""

    respuesta = llm.invoke(prompt)

    if isinstance(respuesta.content, list):
        return respuesta.content[0]["text"]

    return respuesta.content