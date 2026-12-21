
import json
from pathlib import Path

import pandas as pd


# Identifica a pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Caminhos dos arquivos
ARQUIVO_TRANSACOES = BASE_DIR / "data" / "transacoes.csv"
ARQUIVO_PERFIL = BASE_DIR / "data" / "perfil_investidor.json"


def carregar_transacoes():
    """Carrega as movimentações financeiras do arquivo CSV."""
    df = pd.read_csv(ARQUIVO_TRANSACOES, parse_dates=["data"])
    return df


def carregar_perfil():
    """Carrega as informações selecionadas do perfil financeiro."""
    with open(ARQUIVO_PERFIL, "r", encoding="utf-8") as arquivo:
        perfil = json.load(arquivo)

    return perfil


if __name__ == "__main__":

    # Carregando as transações
    transacoes = carregar_transacoes()

    print("\n--- TRANSAÇÕES FINANCEIRAS ---")
    print(transacoes)

    print("\n--- INFORMAÇÕES DO DATAFRAME ---")
    transacoes.info()

    # Carregando o perfil
    perfil = carregar_perfil()

    print("\n--- METAS FINANCEIRAS ---")
    for meta in perfil["metas"]:
        print(meta)

    print("\n--- RESERVA DE EMERGÊNCIA ATUAL ---")
    print(perfil["reserva_emergencia_atual"])
