from langchain_community.document_loaders import PyPDFLoader
import os

CARPETA_PDF = "documentos/pdf"

for archivo in os.listdir(CARPETA_PDF):
    if archivo.endswith(".pdf"):
        ruta = os.path.join(CARPETA_PDF, archivo)

        print(f"Leyendo: {archivo}")

        loader = PyPDFLoader(ruta)
        paginas = loader.load()

        print(f"Este PDF tiene {len(paginas)} páginas")
