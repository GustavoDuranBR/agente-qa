from core.issue_parser import IssueParser
from core.test_case_builder import TestCaseBuilder
from core.markdown_generator import MarkdownGenerator

texto_issue = """
Sistema apresenta nomenclatura incorreta conforme norma vigente.
É necessário validar a exibição correta das informações e
garantir que não haja impacto em cadastros existentes.
"""

issue = IssueParser().parse(texto_issue)

builder = TestCaseBuilder()
test_cases = builder.build(issue)

generator = MarkdownGenerator()

for tc in test_cases:
    path = generator.generate(tc)
    print(f"Arquivo gerado: {path}")
