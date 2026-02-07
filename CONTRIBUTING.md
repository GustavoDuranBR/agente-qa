# 🤝 Contribuindo com o Projeto

Obrigado por considerar contribuir com este projeto 🚀  
Qualquer contribuição é bem-vinda, desde que siga as diretrizes abaixo.

Este projeto ainda está em desenvolvimento ativo.

---

## 📋 Pré-requisitos

Antes de contribuir, certifique-se de que:

- Python 3.10 ou superior está instalado
- Dependências foram instaladas via `requirements.txt`
- O projeto roda localmente sem erros
- Você compreende o fluxo geral:
  
  **GUI → IA → JSON → TestCase → Markdown**

---

## 🧱 Estrutura do Projeto

Contribuições devem respeitar a separação de responsabilidades:

- `core/ai/`  
  Integração com IA, prompts, schemas e validação

- `core/models/`  
  Modelos de domínio (Issue, TestCase, etc.)

- `core/`  
  Regras de negócio e conversão de dados

- `gui.py`  
  Interface gráfica (evitar lógica pesada aqui)

---

## 🧠 Diretrizes de Contribuição

### ✅ Faça

- Escreva código claro e legível
- Mantenha funções pequenas e com responsabilidade única
- Valide saídas da IA sempre que possível
- Atualize o `CHANGELOG.md` se a mudança for relevante
- Teste o fluxo completo antes de submeter alterações

### ❌ Evite

- Misturar lógica de IA com GUI
- Adicionar heurísticas “mágicas” sem documentação
- Quebrar o schema JSON sem atualizar validações
- Commits grandes e não explicados

---

## 🧪 Testes

Antes de enviar uma contribuição:

- Execute o projeto localmente
- Teste pelo menos um fluxo completo de análise
- Verifique se os arquivos Markdown são gerados corretamente

---

## 📝 Commits

Use mensagens claras e objetivas:

feat: adiciona validação de schema na análise da IA
fix: corrige parsing de JSON incompleto
refactor: separa lógica de conversão de TestCase


---

## 🚀 Pull Requests

Ao abrir um Pull Request:

- Descreva claramente o que foi alterado
- Explique o motivo da mudança
- Informe se houve impacto em prompts, schema ou fluxo
- Marque como **WIP** se ainda não estiver finalizado

---

## 📣 Dúvidas e Sugestões

Caso tenha dúvidas ou sugestões, utilize Issues do repositório.

Contribuições bem pensadas são sempre bem-vindas 🙂
