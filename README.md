# Prompt Toolkit — FIAP CP02

## Integrantes
Gabriel Rodrigues Zappelloni - RM: 572060
Felipe Pereira Restivo - RM: 570712

---

## Objetivo
Este projeto implementa um toolkit de Prompt Engineering utilizando Python e Ollama.

O sistema aplica automaticamente:
- Zero-Shot
- Few-Shot
- Chain-of-Thought
- Role Prompting

Depois compara:
- acurácia
- custo
- consistência
- tempo de resposta

E gera:
- CSV
- gráficos
- recomendação automática

---

## Tecnologias Utilizadas

- Python 3.10+
- Ollama
- llama3
- pandas
- matplotlib
- tiktoken
- requests

---

## Estrutura do Projeto

```

PROMPT-TOOLKIT
│
├── main.py
├── llm_client.py
├── prompt_builder.py
├── techniques.py
├── tasks.py
├── evaluator.py
├── report.py
│
├── data
├── prompts
├── output
└── docs

```

---

## Como Executar

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar ambiente virtual

```bash
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Rodar o Ollama

```bash
ollama run llama3
```

### 5. Executar o projeto

```bash
python main.py
```

---

## Técnicas Implementadas

### Zero-Shot
Executa a tarefa sem exemplos.

### Few-Shot
Executa utilizando exemplos de entrada e saída.

### Chain-of-Thought
Executa raciocínio passo a passo.

### Role Prompting
Executa utilizando personas especializadas.

---

## Resultados

O projeto gera:
- resultados.csv
- gráficos automáticos
- comparação entre técnicas

---

## Conclusão

O toolkit permite comparar diferentes estratégias de prompting para descobrir qual abordagem possui melhor desempenho em tarefas de negócio.
