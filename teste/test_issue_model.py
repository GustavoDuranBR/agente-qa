from models.issue import Issue

issue = Issue(
    titulo="Dados não exibidos após atualização",
    descricao="Após atualização do sistema, dados não aparecem na consulta",
    tipo="bug",
)

print(issue.model_dump())
