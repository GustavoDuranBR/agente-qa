import requests
import json


class OllamaClient:
    def __init__(
        self,
        model: str = "qwen2.5:7b-instruct-q4_0",
        timeout: int = 300000
    ):
        self.model = model
        self.timeout = timeout
        self.url = "http://localhost:11434/api/generate"

    def generate(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 800,     # reduzido
                "temperature": 0.1,
                "top_p": 0.9
            }
        }

        response = requests.post(
            self.url,
            json=payload,
            timeout=self.timeout,
        )

        response.raise_for_status()

        data = response.json()
        return data.get("response", "")
