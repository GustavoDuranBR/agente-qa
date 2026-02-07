from core.ai.ollama_client import OllamaClient

client = OllamaClient(model="mistral")

prompt = """
Você é um QA SÊNIOR focado em evitar incidentes em produção.
Atue como alguém experiente em integrações, APIs, ERP TOTVS, eSocial e regras condicionais.

Seja técnico, direto e prático.
Não seja genérico.
Não contradiga a regra de negócio.

A partir da issue abaixo, responda seguindo exatamente esta estrutura:

1. Entendimento da Demanda (até 3 linhas)
- Qual é a regra de negócio
- O que muda tecnicamente no payload
- Onde está o principal risco (integração, contrato, dado ou regressão)

2. Pontos Críticos de Teste (3 a 4)
Liste apenas pontos que:
- Podem causar incidente em produção
- Envolvem regra condicional, contrato de API ou persistência
- Não são óbvios

Cada ponto deve ser específico.

3. Para cada ponto crítico, informe:
- Risco concreto (ex: quebra de contrato, dado inválido, regressão silenciosa)
- O que validar exatamente, escolhendo pelo menos DOIS:
  - payload (campo existe? é null? é enviado?)
  - retorno da API (status e erro)
  - persistência do dado
  - logs ou reprocessamento

4. Casos de Teste Essenciais (3 a 4)
Crie casos EXECUTÁVEIS e específicos.

Para cada caso:
- ID
- Tipo (positivo, negativo, regressão ou integração)
- Cenário técnico claro
- Validação objetiva (o que comprova sucesso ou falha)

Regras obrigatórias:
- Nunca confundir campo ausente com campo null
- Nunca contrariar a regra da issue
- Sempre considerar impacto em outros tipos além do principal
- Evitar frases genéricas como “verificar se funciona”

Issue para análise:
Issue DRHSSTPT-1724 - [RM] [QUIRONS] Evolução de APIs - PERSON
Cenário: Alterar o envio do atributo registration na API PERSON integrada entre ERP TOTVS e QUIRONS, conforme regra de negócio validada em 03/02/2026, onde para CANDIDATO o campo deve ser enviado como null.

Como sistema integrador do ERP TOTVS
Quero ajustar o envio do atributo registration na API PERSON
Para garantir conformidade com a regra de negócio da Quirons no cadastro de candidatos

Dado
"Que o tipo de pessoa identificado no ERP TOTVS é CANDIDATO e existe valor preenchido para o campo registration"

Quando
"O payload de integração for montado e enviado para a API PERSON da Quirons"

Então
"O campo registration deve ser enviado explicitamente como null no payload"

Pressuposto(s):
"O tipo de pessoa CANDIDATO está corretamente identificado no ERP"
"A API PERSON aceita o campo registration com valor null"
Critérios de Aceite:
"Para tipo de pessoa CANDIDATO, o campo registration deve ser sempre enviado como null, independentemente do valor existente no ERP"
"""

response = client.generate(prompt)
print(response)
