print("Iniciando projeto...")

from llm_client import LLMClient

client = LLMClient()

print("Enviando teste para o Ollama...")

resposta = client.chat("Diga apenas: funcionando")

print(resposta)