from core.issue_parser import IssueParser
from core.test_case_builder import TestCaseBuilder
from core.markdown_generator import MarkdownGenerator

texto_issue = """
Issue DRHSSTPT-196 - Caracteres inválidos
Na listagem de CID's (MT0728A), tem vários registros que está com caracteres inválidos.
"""

#Parse da issue (ID será extraído do texto)
issue = IssueParser().parse(texto_issue)

#Build dos casos de teste
builder = TestCaseBuilder()
test_cases = builder.build(issue)

#Geração dos arquivos Markdown com nomenclatura correta
generator = MarkdownGenerator()

for tc in test_cases:
    path = generator.generate(tc)
    print(f"Arquivo gerado: {path}")
