# 🧠 Agente QA — Geração Inteligente de Casos de Teste

> ⚠️ **Status do Projeto**
>
> Este projeto **ainda está em desenvolvimento ativo**.  
> Funcionalidades, arquitetura e fluxos podem evoluir e sofrer ajustes ao longo do tempo.

---

## 🎯 Visão Geral

O **Agente QA** é uma ferramenta desktop que utiliza **IA local (LLM via Ollama)** para **analisar demandas**, identificar **riscos técnicos reais** e gerar **casos de teste executáveis** a partir de textos de issues, histórias ou requisitos.

O objetivo do projeto é usar IA como **motor de análise e raciocínio**, e não apenas como um gerador de texto genérico.

---

## 🧩 O que o Agente QA faz

- Analisa textos de demandas técnicas
- Identifica regras de negócio e mudanças técnicas
- Detecta pontos críticos e riscos reais
- Gera casos de teste objetivos e executáveis
- Valida a saída da IA com **JSON Schema**
- Converte o JSON diretamente em **objetos de TestCase**
- Exporta os casos em **Markdown**
- Tudo controlado via **interface gráfica**

O projeto é **agnóstico de tecnologia** e pode ser utilizado para qualquer tipo de software:

- Sistemas web
- APIs
- Backends
- Integrações
- Aplicações desktop
- Microsserviços
- Sistemas legados

---

## 🏗️ Arquitetura do Projeto

```text
agente_qa/
│
├── core/
│   ├── ai/
│   │   ├── qa_analyzer.py        # Orquestra IA + validação de schema
│   │   ├── ollama_client.py      # Cliente HTTP para Ollama
│   │   ├── prompts/
│   │   │   └── qa_senior_json.prompt
│   │   ├── schemas/
│   │   │   └── qa_analysis.schema.json
│   │
│   ├── test_case_factory.py     # JSON → TestCase (sem heurística)
│   ├── markdown_generator.py    # TestCase → Markdown
│
├── models/
│   ├── test_case.py
│   └── test_step.py
│
├── gui.py                       # Interface gráfica (Tkinter)
├── requirements.txt
├── .gitignore
└── README.md
````

---

## 🧠 Filosofia do Projeto

* IA **não decide sozinha**
* IA **não inventa regra**
* IA **não gera texto solto**
* IA **opera dentro de um contrato rígido (schema)**

O Agente QA usa IA como **cérebro analítico**, enquanto a aplicação mantém:

* Controle
* Validação
* Estrutura
* Reprodutibilidade

---

## 🤖 IA Utilizada

* **Motor:** Ollama (execução local)
* **Modelo recomendado:**

  ```bash
  qwen2.5:7b-instruct-q4_0
  ```

### Por que esse modelo?

* Boa performance em CPU
* Respostas mais rápidas
* Boa aderência a prompts estruturados
* Melhor controle de saída em JSON
* Sem custo financeiro
* Execução totalmente local

> O modelo pode ser trocado sem alterar a arquitetura do projeto.

---

## 🧰 Requisitos

### Geral

* Python **3.10 ou superior**
* Ollama instalado e rodando localmente
* Modelo compatível já baixado no Ollama

### Dependências Python

Arquivo `requirements.txt`:

```txt
requests>=2.31.0
jsonschema>=4.21.0
PyYAML>=6.0.0
python-docx>=1.1.0      
rich>=13.7.0            
```

---

## 🖥️ Instalação — Windows

### 1️⃣ Instalar Python

[https://www.python.org/downloads/](https://www.python.org/downloads/)

> Marque a opção **“Add Python to PATH”**

---

### 2️⃣ Instalar Ollama

[https://ollama.com/download](https://ollama.com/download)

Após instalar:

```powershell
ollama pull qwen2.5:7b-instruct-q4_0
```

---

### 3️⃣ Clonar o projeto

```powershell
git clone https://github.com/SEU_USUARIO/agente_qa.git
cd agente_qa
```

---

### 4️⃣ Criar ambiente virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
```

---

### 5️⃣ Instalar dependências

```powershell
pip install -r requirements.txt
```

---

### 6️⃣ Executar a aplicação

```powershell
python gui.py
```

---

## 🐧 Instalação — Linux

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git -y
```

Instalar Ollama:

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5:7b-instruct-q4_0
```

Clonar e executar:

```bash
git clone https://github.com/SEU_USUARIO/agente_qa.git
cd agente_qa
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python gui.py
```

---

## 🖱️ Fluxo de Uso

1. Cole o texto da issue ou requisito
2. Clique em **Analisar Issue**
3. Aguarde a análise da IA
4. Revise pontos críticos e riscos
5. Selecione os casos desejados
6. Gere os casos de teste em Markdown

---

## 🛡️ Características Técnicas

* Execução 100% local
* Sem dependência de serviços externos
* Validação rígida via JSON Schema
* Proteção contra respostas malformadas
* Conversão direta JSON → TestCase
* Arquitetura modular e extensível

---

## 🚧 Evoluções Planejadas

* Pipeline em múltiplas etapas (análise → testes → exportação)
* Execução via CLI
* Importação de documentos (PDF, DOCX)
* Histórico de análises
* Templates por tipo de sistema
* Suporte a múltiplos idiomas

---

## 📄 Licença

MIT License

