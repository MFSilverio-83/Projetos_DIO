from src.analise_financeira import calcular_resumo
from src.analise_metas import analisar_metas

def obter_dados_assistente():

    # Obtém os resultados financeiros
    receitas, despesas, saldo, gastos_categoria = calcular_resumo()

    # Obtém a análise das metas
    metas = analisar_metas()

    # Organiza todas as informações
    dados = {
    "financeiro": {
        "receitas": float(receitas),
        "despesas": float(despesas),
        "saldo": float(saldo),
        "gastos_categoria": {
            categoria: float(valor)
            for categoria, valor in gastos_categoria.items()
        }
    },
    "metas": metas
}

    return dados

if __name__ == "__main__":

    dados = obter_dados_assistente()

    print("\n--- DADOS CONSOLIDADOS DO ASSISTENTE ---")

    print("\nRESUMO FINANCEIRO:")
    print(dados["financeiro"])

    print("\nMETAS FINANCEIRAS:")
    for meta in dados["metas"]:
        print(meta)