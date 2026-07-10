from docx import Document
import os
import pandas as pd


CARPETA_WORD = "documentos/word"
CARPETA_CSV = "documentos/csv"


def leer_word():
    documentos = []

    for archivo in os.listdir(CARPETA_WORD):
        if archivo.endswith(".docx"):
            ruta = os.path.join(CARPETA_WORD, archivo)

            doc = Document(ruta)

            texto = ""

            for parrafo in doc.paragraphs:
                texto += parrafo.text + "\n"

            documentos.append(
                {
                    "nombre": archivo,
                    "contenido": texto
                }
            )

    return documentos


if __name__ == "__main__":

    documentos = leer_word()

    print(f"Se encontraron {len(documentos)} documentos.\n")

    for doc in documentos:
        print("=" * 50)
        print(doc["nombre"])
        print(doc["contenido"][:300])