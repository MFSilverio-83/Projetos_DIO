from src.carregar_dados import carregar_transacoes

def calcular_resumo():

    df = carregar_transacoes()

    # Soma das receitas
    receitas = df.loc[df["tipo"] == "entrada", "valor"].sum()

    # Soma das despesas
    despesas = df.loc[df["tipo"] == "saida", "valor"].sum()

    # Saldo
    saldo = receitas - despesas

    # Despesas agrupadas por categoria
    gastos_categoria = (
        df[df["tipo"] == "saida"]
        .groupby("categoria")["valor"]
        .sum()
        .sort_values(ascending=False)
    )

    return receitas, despesas, saldo, gastos_categoria


if __name__ == "__main__":

    receitas, despesas, saldo, gastos_categoria = calcular_resumo()

    print("\n--- RESUMO FINANCEIRO ---")
    print(f"Receitas: R$ {receitas:.2f}")
    print(f"Despesas: R$ {despesas:.2f}")
    print(f"Saldo: R$ {saldo:.2f}")

    print("\n--- GASTOS POR CATEGORIA ---")
    print(gastos_categoria)
