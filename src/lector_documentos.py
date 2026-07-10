from docx import Document as WordDocument
from langchain_core.documents import Document
import os

CARPETA_WORD = "documentos/word"


def leer_word():
    documentos = []

    for archivo in os.listdir(CARPETA_WORD):
        if archivo.endswith(".docx"):
            ruta = os.path.join(CARPETA_WORD, archivo)

            doc = WordDocument(ruta)

            texto = ""

            for parrafo in doc.paragraphs:
                texto += parrafo.text + "\n"

            documentos.append(
                Document(
                    page_content=texto,
                    metadata={"source": archivo}
                )
            )

    return documentos


if __name__ == "__main__":

    documentos = leer_word()

    print(f"Se encontraron {len(documentos)} documentos.\n")

    for doc in documentos:
        print("=" * 50)
        print(doc.metadata["source"])
        print(doc.page_content[:300])