import yaml
from pathlib import Path
from typing import List, Dict, Any


class KnowledgeBase:
    """
    Responsável por carregar a base de conhecimento declarativa
    utilizada pelo IssueParser.

    Mantém o sistema resiliente a:
    - arquivos ausentes
    - YAML inválido
    - estrutura incorreta
    """

    def __init__(self, base_dir: str = "knowledge_base"):
        self.base_dir = Path(base_dir)

        self.test_items = self._load(
            filename="test_items.yaml",
            root_key="test_items",
        )

        self.risks = self._load(
            filename="risks.yaml",
            root_key="risks",
        )

    def _load(self, filename: str, root_key: str) -> List[Dict[str, Any]]:
        path = self.base_dir / filename

        # Arquivo inexistente → base vazia (comportamento seguro)
        if not path.exists():
            print(f"⚠️ KnowledgeBase: arquivo não encontrado: {path}")
            return []

        try:
            with open(path, encoding="utf-8") as f:
                data = yaml.safe_load(f)

            # YAML vazio ou inválido
            if not isinstance(data, dict):
                print(f"⚠️ KnowledgeBase: estrutura inválida em {filename}")
                return []

            rules = data.get(root_key, [])

            # Estrutura esperada: lista de regras
            if not isinstance(rules, list):
                print(f"⚠️ KnowledgeBase: '{root_key}' não é uma lista em {filename}")
                return []

            # Validação mínima das regras
            valid_rules = []
            for rule in rules:
                if (
                    isinstance(rule, dict)
                    and "name" in rule
                    and "patterns" in rule
                    and isinstance(rule["patterns"], list)
                ):
                    valid_rules.append(rule)
                else:
                    print(
                        f"⚠️ KnowledgeBase: regra inválida ignorada em {filename}: {rule}"
                    )

            return valid_rules

        except Exception as e:
            print(f"❌ KnowledgeBase: erro ao carregar {filename}: {e}")
            return []
