import os

from src.lector_documentos import leer_word
from src.vectorstore import crear_vectorstore, cargar_vectorstore
from src.chatbot import crear_chat, generar_respuesta


if os.path.exists("vectorstore/index.faiss"):

    print("📂 Cargando base vectorial...")

    vectorstore = cargar_vectorstore()

    print("✅ Base vectorial cargada.")

else:

    print("📄 Leyendo documentos...")

    documentos = leer_word()

    print(f"Se leyeron {len(documentos)} documentos.")

    print("🧠 Creando base vectorial...")

    vectorstore = crear_vectorstore(documentos)

    print("✅ Base vectorial creada correctamente.")


retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

llm = crear_chat()

print("\n🤖 ClimaBot AI")
print("Escribí tu consulta.")
print("Para salir escribí: salir\n")


while True:

    pregunta = input("❓ Vos: ")

    if pregunta.lower() == "salir":
        print("\n👋 ¡Hasta luego!")
        break

    documentos_encontrados = retriever.invoke(pregunta)

    respuesta = generar_respuesta(
        llm,
        documentos_encontrados,
        pregunta
    )

    print("\n🤖 ClimaBot AI\n")
    print(respuesta)

    print("\n📄 Fuentes:")

    for doc in documentos_encontrados:
        print("-", doc.metadata["source"])

    print("\n" + "-" * 60 + "\n")