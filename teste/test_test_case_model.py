from models.test_case import TestCase, TestStep

tc = TestCase(
    id="CT-001",
    titulo="Validar exibição correta de nomenclatura",
    objetivo="Garantir que a nomenclatura exibida esteja conforme a regra definida",
    pre_condicoes=[
        "Usuário com permissão de acesso",
        "Cadastro existente"
    ],
    passos=[
        TestStep(
            ordem=1,
            acao="Acessar o cadastro",
            resultado_esperado="Tela carregada com sucesso"
        ),
        TestStep(
            ordem=2,
            acao="Verificar nomenclatura exibida",
            resultado_esperado="Nomenclatura exibida conforme regra"
        ),
    ],
    resultado_esperado_final="Nomenclatura correta exibida em todos os pontos",
    tipo="funcional",
    prioridade="alta",
    referencia_issue="DRHSSTPT-1397"
)

print(tc.model_dump(exclude_none=True))
