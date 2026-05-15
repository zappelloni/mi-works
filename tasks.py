
TASKS = [
    {
        "nome": "classificacao_sentimento",
        "tipo": "classificacao",
        "instrucao": "Classifique o sentimento",
        "formato_output": "POSITIVO, NEGATIVO ou NEUTRO",
        "exemplos_fewshot": [
            {
                "input": "Adorei o produto",
                "output": "POSITIVO"
            },
            {
                "input": "Horrivel",
                "output": "NEGATIVO"
            }
        ],
        "passos_cot": [
            "Identifique emoções",
            "Analise palavras positivas",
            "Analise palavras negativas",
            "Defina a classe"
        ],
        "persona": "analista_cx"
    },

    {
        "nome": "extracao_produtos",
        "tipo": "extracao",
        "instrucao": "Extraia produto e preco",
        "formato_output": "JSON",
        "exemplos_fewshot": [
            {
                "input": "Notebook Dell por R$3000",
                "output": '{"produto":"Notebook Dell","preco":"R$3000"}'
            }
        ],
        "passos_cot": [
            "Identifique o produto",
            "Identifique o preco",
            "Monte o JSON"
        ],
        "persona": "especialista_vendas"
    }
]