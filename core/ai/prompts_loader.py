from pathlib import Path


class PromptLoader:
    BASE_PATH = Path(__file__).parent / "prompts"

    @staticmethod
    def load(prompt_name: str) -> str:
        """
        Carrega um arquivo .prompt da pasta prompts
        """
        prompt_path = PromptLoader.BASE_PATH / prompt_name

        if not prompt_path.exists():
            raise FileNotFoundError(f"Prompt não encontrado: {prompt_path}")

        return prompt_path.read_text(encoding="utf-8")
