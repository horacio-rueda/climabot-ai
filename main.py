from src.lector_documentos import leer_word
from src.vectorstore import crear_vectorstore

print("📄 Leyendo documentos...")
documentos = leer_word()

print(f"Se leyeron {len(documentos)} documentos.")

print("🧠 Creando base vectorial...")
vectorstore = crear_vectorstore(documentos)

print("✅ Base vectorial creada correctamente.")

# Crear el buscador
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

print("\n🔎 Probando búsqueda...\n")

consulta = "¿Cuál es la garantía de los equipos?"

documentos_encontrados = retriever.invoke(consulta)

for i, doc in enumerate(documentos_encontrados, start=1):
    print("=" * 50)
    print(f"Documento {i}")
    print(doc.metadata)
    print(doc.page_content[:300])