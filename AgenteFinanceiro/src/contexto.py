import json

from src.assistente import obter_dados_assistente
from src.carregar_dados import carregar_transacoes


def preparar_contexto():

    # Obtém todos os dados consolidados
    dados = obter_dados_assistente()

    # Identifica o período das movimentações
    transacoes = carregar_transacoes()

    data_inicial = transacoes["data"].min()
    data_final = transacoes["data"].max()

    periodo = data_inicial.strftime("%m/%Y")

    if data_inicial.month != data_final.month or data_inicial.year != data_final.year:
        periodo = (
            f"{data_inicial.strftime('%m/%Y')} até "
            f"{data_final.strftime('%m/%Y')}"
        )

    financeiro = dados["financeiro"]
    metas = dados["metas"]

    # Organiza o contexto financeiro
    contexto = {
        "resumo_financeiro": {
            "receitas": financeiro["receitas"],
            "despesas": financeiro["despesas"],
            "saldo": financeiro["saldo"],
            "periodo_dados": periodo,
        },

        "gastos_por_categoria": financeiro["gastos_categoria"],

        "metas_financeiras": metas
    }

    return contexto

def preparar_contexto_json():

    contexto = preparar_contexto()

    contexto_json = json.dumps(
        contexto,
        ensure_ascii=False,
        indent=4
    )

    return contexto_json

if __name__ == "__main__":

    contexto = preparar_contexto()

    # Converte o dicionário para JSON
    contexto_json = json.dumps(
        contexto,
        indent=4,
        ensure_ascii=False
    )

    print("\n--- CONTEXTO FINANCEIRO EM JSON ---")

    print(contexto_json)