from core.ai.ollama_client import OllamaClient

client = OllamaClient()

prompt = 'Responda apenas com este JSON: {"ok": true}'

response = client.generate(prompt)

print(response)
