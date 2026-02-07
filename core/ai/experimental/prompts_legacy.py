def enrich_test_cases_prompt(issue_text: str, test_cases_text: str) -> str:
    return f"""
Você é um QA SÊNIOR especialista em sistemas corporativos, SST, eSocial e regras legais.

Contexto da Issue:
{issue_text}

Casos de teste base:
{test_cases_text}

Tarefa:
- Melhore os casos de teste
- Adicione variações relevantes
- Inclua cenários negativos e de borda
- Considere impacto legal, versionamento e consistência de dados
- NÃO invente funcionalidades inexistentes
- NÃO repita os casos já existentes
- Retorne texto claro e estruturado

Resposta:
"""
