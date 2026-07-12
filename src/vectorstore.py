from langchain.text_splitter import RecursiveCharacterTextSplitter


def dividir_documentos(documentos):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_documents(documentos)