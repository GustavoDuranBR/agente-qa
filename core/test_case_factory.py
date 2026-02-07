from typing import List
from models.test_case import TestCase, TestStep


class TestCaseFactory:
    """
    Converte JSON validado da IA em objetos TestCase.
    Nenhuma heurística é aplicada aqui.
    """

    @staticmethod
    def from_ai_json(ai_json: dict) -> List[TestCase]:
        if "test_cases" not in ai_json:
            raise ValueError("JSON da IA não contém 'test_cases'")

        test_cases = []

        for tc in ai_json["test_cases"]:
            steps = [
                TestStep(
                    ordem=index + 1,
                    acao=step["action"],
                    resultado_esperado=step["expected_result"],
                )
                for index, step in enumerate(tc["steps"])
            ]

            test_case = TestCase(
                id=tc["id"],
                titulo=tc["scenario"],
                objetivo=tc["scenario"],
                pre_condicoes=tc["preconditions"],
                passos=steps,
                resultado_esperado_final=tc["final_validation"],
                tipo=tc["type"],
                prioridade="alta",
                referencia_issue=ai_json["issue_id"],
            )

            test_cases.append(test_case)

        return test_cases

