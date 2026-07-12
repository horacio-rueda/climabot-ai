from src.lector_documentos import leer_word
from src.vectorstore import crear_vectorstore

print("📄 Leyendo documentos...")

documentos = leer_word()

print(f"Se leyeron {len(documentos)} documentos.")

print("🧠 Creando base vectorial...")

vectorstore = crear_vectorstore(documentos)

print("✅ Base vectorial creada correctamente.")