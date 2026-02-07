from typing import List
from models.issue import Issue
from models.test_case import TestCase, TestStep


class TestCaseBuilder:
    """
    Responsável por gerar casos de teste estruturados
    a partir de uma Issue analisada.
    """

    def build(self, issue: Issue) -> List[TestCase]:
        test_cases: List[TestCase] = []

        for index, item in enumerate(issue.itens_testaveis, start=1):
            tc = self._build_test_case(issue, item, index)
            test_cases.append(tc)

        return test_cases

    # ----------------------------
    # Builders internos
    # ----------------------------

    def _build_test_case(self, issue: Issue, item_testavel: str, index: int) -> TestCase:
        titulo = self._build_title(item_testavel)
        objetivo = self._build_objective(item_testavel)

        passos = self._default_steps(item_testavel)

        return TestCase(
            id=f"CT-{index:03d}",
            titulo=titulo,
            objetivo=objetivo,
            pre_condicoes=self._default_preconditions(),
            passos=passos,
            resultado_esperado_final=self._build_final_result(item_testavel),
            tipo=self._infer_test_type(item_testavel),
            prioridade=self._infer_priority(issue),
            referencia_issue=issue.id,
        )

    # ----------------------------
    # Componentes do TestCase
    # ----------------------------

    def _build_title(self, item_testavel: str) -> str:
        return f"Validar {item_testavel.lower()}"

    def _build_objective(self, item_testavel: str) -> str:
        return f"Garantir que {item_testavel.lower()} esteja conforme o esperado"

    def _build_final_result(self, item_testavel: str) -> str:
        return (
            f"{item_testavel} ocorre conforme definido "
            f"pelas regras e comportamentos esperados do sistema"
        )

    def _default_preconditions(self) -> List[str]:
        return [
            "Ambiente disponível para testes",
            "Usuário com permissão adequada",
            "Dados previamente cadastrados quando aplicável",
        ]

    def _default_steps(self, item_testavel: str) -> List[TestStep]:
        return [
            TestStep(
                ordem=1,
                acao="Acessar o sistema",
                resultado_esperado="Sistema acessado com sucesso",
            ),
            TestStep(
                ordem=2,
                acao=f"Localizar a funcionalidade relacionada a {item_testavel.lower()}",
                resultado_esperado="Funcionalidade localizada com sucesso",
            ),
            TestStep(
                ordem=3,
                acao=f"Executar ação relacionada a {item_testavel.lower()}",
                resultado_esperado=(
                    f"O sistema apresenta comportamento correto para "
                    f"{item_testavel.lower()}"
                ),
            ),
        ]

    # ----------------------------
    # Inferências
    # ----------------------------

    def _infer_test_type(self, item_testavel: str) -> str:
        item = item_testavel.lower()

        if "regra" in item or "legal" in item or "norma" in item:
            return "funcional / compliance"

        if "impacto" in item or "regressão" in item:
            return "regressão"

        if "integração" in item or "evento" in item:
            return "integração"

        return "funcional"

    def _infer_priority(self, issue: Issue) -> str:
        """
        Define prioridade com base nos riscos identificados.
        """
        if not issue.riscos:
            return "média"

        riscos_criticos = [
            "Risco de não conformidade legal ou normativa",
            "Risco de envio incorreto ao eSocial",
            "Risco à saúde do trabalhador",
        ]

        for risco in issue.riscos:
            if risco in riscos_criticos:
                return "alta"

        return "média"
    
    # ----------------------------
    # Builder a partir de IA (JSON)
    # ----------------------------

    def build_from_ai(self, ai_analysis: dict) -> List[TestCase]:
        """
        Gera casos de teste a partir da análise estruturada da IA.
        """
        test_cases: List[TestCase] = []

        for tc in ai_analysis.get("test_cases", []):
            passos = []

            for index, step in enumerate(tc.get("steps", []), start=1):
                passos.append(
                    TestStep(
                        ordem=index,
                        acao=step.get("action"),
                        resultado_esperado=step.get("expected_result"),
                    )
                )

            test_case = TestCase(
                id=tc.get("id"),
                titulo=tc.get("scenario"),
                objetivo=f"Caso gerado a partir de análise de risco da issue {ai_analysis.get('issue_id')}",
                pre_condicoes=tc.get("preconditions", []),
                passos=passos,
                resultado_esperado_final=tc.get("final_validation"),
                tipo=tc.get("type"),
                prioridade="alta",  # IA já filtra casos críticos
                referencia_issue=ai_analysis.get("issue_id"),
            )

            test_cases.append(test_case)

        return test_cases

