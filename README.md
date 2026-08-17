# 🤖 ClimaBot AI

Asistente inteligente para responder consultas sobre climatización utilizando Python, Google Gemini, LangChain y RAG.

## 📌 Descripción

ClimaBot AI es un asistente desarrollado como parte del Challenge Alura Agente.

El proyecto utiliza documentación de una empresa como fuente de información para responder preguntas de los colaboradores, combinando búsqueda semántica y generación de respuestas mediante inteligencia artificial.

El objetivo es facilitar el acceso a información interna y reducir el tiempo necesario para encontrar respuestas en la documentación.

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
├── .gitignore
├── aplicación.py      # Aplicación principal
├── main.py            # Ejecución y pruebas del proyecto
├── requirements.txt   # Dependencias de Python
└── README.md
