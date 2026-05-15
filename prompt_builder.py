
def montar_prompt(instrucao, contexto, input_dados, formato_output):
    if not instrucao:
        raise ValueError("Instrucao vazia")

    prompt = f"""
INSTRUCAO:
{instrucao}

CONTEXTO:
{contexto}

INPUT:
{input_dados}

FORMATO DE SAIDA:
{formato_output}
"""

    return prompt


def adicionar_exemplos(prompt, exemplos):
    texto = "\nEXEMPLOS:\n"

    for ex in exemplos:
        texto += f"Input: {ex['input']}\n"
        texto += f"Output: {ex['output']}\n\n"

    return texto + prompt


def adicionar_cot(prompt, passos):
    texto = "\nAnalise passo a passo:\n"

    for i, passo in enumerate(passos, start=1):
        return texto + prompt