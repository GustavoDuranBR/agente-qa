# 📜 Changelog

Todas as mudanças relevantes deste projeto serão documentadas neste arquivo.

O formato segue o padrão **Keep a Changelog**, e o versionamento é inspirado em **Semantic Versioning**.

Este projeto está em desenvolvimento ativo.

---

## [Unreleased]

### Adicionado
- Pipeline completo GUI → IA → JSON → TestCase → Markdown
- Validação da saída da IA utilizando JSON Schema
- Conversão direta de JSON em objetos TestCase (sem heurística)
- Interface gráfica para análise de issues e geração de casos de teste
- Barra de progresso e feedback visual durante análise da IA
- Suporte a múltiplos modelos locais via Ollama

### Alterado
- Estratégia de prompts para reduzir respostas inválidas
- Ajustes no timeout e parâmetros de geração da IA
- Melhor separação de responsabilidades entre módulos

### Corrigido
- Erros de parsing de JSON retornado pela IA
- Problemas de timeout em chamadas longas
- Inconsistências entre schema e saída da IA

---

## [0.1.0] – Versão Inicial

### Adicionado
- Estrutura base do projeto
- Geração de casos de teste a partir de texto livre
- Exportação de casos de teste em Markdown
- Primeira versão funcional da GUI

---
