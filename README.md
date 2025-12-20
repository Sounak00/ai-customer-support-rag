# AI Customer Support RAG System

An **AI-powered Customer Support Chatbot** built using **FastAPI**, **Retrieval-Augmented Generation (RAG)**, **MySQL**, and a **locally hosted LLM via Ollama**.  
The system answers customer queries based strictly on company FAQs and escalates unanswered queries to a human agent.

---


Demo Video :
https://github.com/user-attachments/assets/0c9dd73b-4482-424e-a17a-551fb0986bca


##  Features

- **Retrieval-Augmented Generation (RAG)** using FAQ data
- **Local LLM integration (Ollama)** — no paid API required
- **FastAPI backend** with RESTful `/chat` endpoint
- **Frontend chat UI** (HTML, CSS, JavaScript)
- Secure configuration using `.env` files
- Prevents hallucination by answering only from provided context

---

## Tech Stack

### Backend
- Python 3.10+
- FastAPI
- Ollama (LLM runtime)

### Frontend
- HTML
- CSS
- JavaScript (Fetch API)

### AI / NLP
- Retrieval-Augmented Generation (RAG)
- Local LLM (`phi3:mini`)


