import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST")
MODEL = os.getenv("MODEL")


class LLMClient:
    def __init__(self):
        self.url = f"{OLLAMA_HOST}/api/chat"

    def chat(self, prompt, system="", temp=0.5, max_tokens=300):
        start = time.time()

        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": temp,
                "num_predict": max_tokens
            }
        }

        try:
            response = requests.post(
                self.url,
                json=payload,
                timeout=120
            )

            data = response.json()

            end = time.time()

            texto = data["message"]["content"]

            return {
                "resposta": texto,
                "tempo_ms": round((end - start) * 1000, 2)
            }

        except Exception as e:
            return {
                "erro": str(e)
            }