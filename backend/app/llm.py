import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3:mini"

def generate_answer(prompt: str) -> str:
    """
    Generate response using local Ollama LLM (FREE).
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        return response.json()["response"].strip()

    except requests.exceptions.RequestException as e:
        return "Sorry, the AI service is temporarily unavailable."
