# 🗺️ Roadmap do Projeto

Este documento descreve a direção evolutiva do projeto.
As funcionalidades listadas representam objetivos técnicos e não garantias de entrega.

O projeto encontra-se em **fase de desenvolvimento ativo**.

---

## ✅ Estado Atual

Atualmente, o projeto é capaz de:

- Analisar uma issue textual usando IA local
- Identificar regra de negócio, riscos e pontos críticos
- Gerar casos de teste estruturados a partir da análise
- Validar a saída da IA via JSON Schema
- Converter o JSON em objetos de TestCase sem heurística
- Gerar documentação de casos de teste em Markdown
- Executar todo o fluxo via interface gráfica (GUI)

Fluxo atual:

```

GUI → IA → JSON validado → TestCase → Markdown

```

---

## 🔜 Próximos Passos (Curto Prazo)

- Melhorar controle de timeout e retries na chamada da IA
- Ajustar prompts para respostas mais curtas e consistentes
- Melhorar feedback visual da GUI durante processamento
- Refinar schema JSON com base em novos cenários reais
- Melhorar tratamento de erros de parsing e validação

---

## 🚧 Evoluções Planejadas (Médio Prazo)

- Separar o pipeline em múltiplas etapas:
  - Análise
  - Criação de cenários
  - Geração de casos de teste
  - Serialização final em JSON
- Permitir execução sem GUI (modo CLI)
- Suporte a múltiplos modelos de IA local
- Configuração de modelos via arquivo `.env` ou config

---

## 🧠 Ideias Futuras (Longo Prazo)

- Importação de evidências existentes (PDF, DOCX)
- Criação de base de conhecimento local
- Comparação entre análises antigas e novas
- Versionamento de casos de teste gerados
- Integração com pipelines de CI

---

## ❌ Fora do Escopo (por enquanto)

- Execução automática de testes
- Integração direta com ferramentas de gestão
- Armazenamento em banco de dados
- IA como orquestrador de execução

Essas ideias podem ser reavaliadas no futuro.

