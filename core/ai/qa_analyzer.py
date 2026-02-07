import json
import re
from pathlib import Path
from jsonschema import validate, ValidationError

from core.ai.ollama_client import OllamaClient


class QAAnalyzer:
    def __init__(self):
        self.client = OllamaClient()
        self.schema = self._load_schema()
        self.prompt_template = self._load_prompt()

    def _load_schema(self) -> dict:
        path = Path("core/ai/schemas/qa_analysis.schema.json")
        return json.loads(path.read_text(encoding="utf-8"))

    def _load_prompt(self) -> str:
        path = Path("core/ai/prompts/qa_senior_json.prompt")
        return path.read_text(encoding="utf-8")

    def _extract_json(self, text: str) -> str:
        """
        Extrai o primeiro bloco JSON válido da resposta da IA.
        Evita erro de parsing por texto extra ou corte parcial.
        """
        match = re.search(r"\{.*\}$", text.strip(), re.DOTALL)
        if not match:
            raise ValueError("Nenhum bloco JSON válido encontrado na resposta da IA.")
        return match.group(0)

    def analyze(self, issue_text: str) -> dict:
        prompt = self.prompt_template.replace("{{ISSUE_TEXT}}", issue_text)

        raw_response = self.client.generate(prompt)

        try:
            json_text = self._extract_json(raw_response)
            parsed = json.loads(json_text)

            if not isinstance(parsed, dict):
                raise ValueError(
                    "IA retornou JSON válido, mas a raiz não é um objeto JSON."
                )
            
        except Exception as e:
            raise ValueError(
                "IA retornou saída inválida ou JSON malformado.\n"
                f"Resposta bruta:\n{raw_response}"
            ) from e

        try:
            validate(instance=parsed, schema=self.schema)
        except ValidationError as e:
            raise ValueError(f"Saída da IA fora do schema: {e.message}") from e

        return parsed
