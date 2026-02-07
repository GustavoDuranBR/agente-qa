import re
from models.issue import Issue
from core.text_normalizer import normalize_text
from core.knowledge_base import KnowledgeBase


class IssueParser:
    """
    Parser genérico de issues.
    Extrai ID, classifica tipo, riscos e itens testáveis
    utilizando uma base de conhecimento externa.
    """

    def __init__(self):
        self.kb = KnowledgeBase()

    def parse(self, raw_text: str) -> Issue:
        texto = normalize_text(raw_text.strip())

        issue_id = self._extract_issue_id(texto)
        print("DEBUG [IssueParser] ID encontrado:", issue_id)

        return Issue(
            id=issue_id,
            titulo=self._extract_title(texto),
            descricao=texto,
            tipo=self._infer_type(texto),
            riscos=self._infer_risks(texto),
            itens_testaveis=self._infer_test_items(texto),
        )

    # ----------------------------
    # Extrações
    # ----------------------------

    def _extract_issue_id(self, text: str) -> str | None:
        """
        Extrai identificadores no padrão:
        ABC-123, DRHSSTPT-1397, etc.
        """
        match = re.search(r"\b[A-Z]{2,15}-\d{1,6}\b", text)
        return match.group(0) if match else None

    def _extract_title(self, text: str) -> str:
        linhas = [l.strip() for l in text.splitlines() if l.strip()]
        return linhas[0][:120] if linhas else "Demanda sem título explícito"

    # ----------------------------
    # Inferências
    # ----------------------------

    def _infer_type(self, text: str) -> str:
        t = text.lower()

        if re.search(r"erro|falha|incorret|não\s+|problema", t):
            return "bug"
        if re.search(r"melhoria|ajuste|otimiza", t):
            return "melhoria"
        if re.search(r"implementar|criar|novo", t):
            return "nova funcionalidade"

        return "tarefa"

    def _infer_risks(self, text: str) -> list[str]:
        """
        Identifica riscos com base na base de conhecimento.
        """
        t = text.lower()
        riscos = []

        for rule in self.kb.risks:
            for pattern in rule["patterns"]:
                if pattern in t:
                    riscos.append(rule["name"])
                    break

        return list(set(riscos))

    def _infer_test_items(self, text: str) -> list[str]:
        """
        Identifica itens testáveis com base na base de conhecimento.
        """
        t = text.lower()
        itens = []

        for rule in self.kb.test_items:
            for pattern in rule["patterns"]:
                if pattern in t:
                    itens.append(rule["name"])
                    break

        return list(set(itens))
