# 🤖 ClimaBot AI

Asistente inteligente para responder consultas sobre climatización utilizando Python, Google Gemini, LangChain y RAG.

## 📌 Descripción

ClimaBot AI es un asistente inteligente desarrollado con Python para responder consultas relacionadas con documentación de climatización.

El proyecto utiliza RAG (Retrieval-Augmented Generation), LangChain, Google Gemini y FAISS para buscar información relevante en documentos y generar respuestas utilizando inteligencia artificial.

Cuenta con una interfaz web desarrollada con Streamlit y una versión de consola, permite mantener un historial de conversación y muestra las fuentes utilizadas para generar cada respuesta.

El proyecto fue desarrollado como parte del Challenge Alura Agente.

## 🧠 ¿Cómo funciona?

El sistema procesa los documentos disponibles y construye una base de conocimiento que permite recuperar la información relevante para cada consulta.

Flujo general:

Documentos  
↓  
Procesamiento y división del contenido  
↓  
Embeddings  
↓  
FAISS  
↓  
Recuperación de información relevante  
↓  
Google Gemini + LangChain  
↓  
Respuesta al usuario

## 🛠️ Tecnologías utilizadas

- Python
- Streamlit
- LangChain
- Google Gemini
- FAISS
- RAG (Retrieval-Augmented Generation)
- Git
- GitHub
## 📂 Estructura del proyecto


```text
climabot-ai/
│
├── documentos/        # Documentación utilizada como fuente de información
├── src/               # Código fuente del proyecto
├── app.py             # Interfaz web desarrollada con Streamlit
├── main.py            # Versión de consola del chatbot
├── .gitignore
├── requirements.txt   # Dependencias de Python
└── README.md
