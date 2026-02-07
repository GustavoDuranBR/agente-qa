from core.issue_parser import IssueParser

texto_issue = """
Issue DRHSSTPT-1365 No ticket 22935363 foi aberto a* issue de Manutenção DRHSSTPT-315* , entretanto, não foi encaminhada a correção.
No ticket e no JIRA está referenciando um link errado, que não contempla a correção.
Não identificamos a correção liberada, é necessário que avaliem, pois aempresa menciona que está na versão 12.1.2507- 4 e a situação reportada e simulada na issue DRHSSTPT-315 ainda persiste. 
"""

parser = IssueParser()
issue = parser.parse(texto_issue)

print(issue.model_dump(exclude_none=True))
