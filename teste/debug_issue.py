from models.issue import Issue

issue = Issue(
    titulo="Dados não exibidos após atualização",
    descricao="Após atualização do sistema, dados não aparecem na consulta",
    tipo="bug",
)

print("model_dump():")
print(issue.model_dump())

print("\nTipos:")
print(type(issue.id))
print(issue.id is None)
