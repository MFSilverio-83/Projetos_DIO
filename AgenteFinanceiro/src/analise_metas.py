
from datetime import datetime
from src.carregar_dados import carregar_perfil


def analisar_metas():

    perfil = carregar_perfil()

    metas = perfil["metas"]
    reserva_atual = perfil["reserva_emergencia_atual"]

    resultados = []

    for meta in metas:

        nome = meta["meta"]
        valor_necessario = meta["valor_necessario"]
        prazo = meta["prazo"]

        # Verifica a situação do prazo
        data_prazo = datetime.strptime(prazo, "%Y-%m")
        data_atual = datetime.now()

        if (data_prazo.year, data_prazo.month) < (
            data_atual.year, data_atual.month
        ):
            situacao_prazo = "Vencido"
        else:
            situacao_prazo = "Dentro do prazo"

        # Identifica o valor atual da meta
        if "reserva" in nome.lower():
            valor_atual = reserva_atual
        else:
            valor_atual = None

        # Calcula o progresso quando temos o valor atual
        if valor_atual is not None:

            valor_restante = max(valor_necessario - valor_atual, 0)

            progresso = min(
                (valor_atual / valor_necessario) * 100, 100
            )

        else:
            valor_restante = None
            progresso = None

        resultados.append({
            "meta": nome,
            "valor_necessario": valor_necessario,
            "valor_atual": valor_atual,
            "valor_restante": valor_restante,
            "progresso": progresso,
            "prazo": prazo,
            "situacao_prazo": situacao_prazo,
        })

    return resultados


if __name__ == "__main__":

    metas = analisar_metas()

    print("\n--- ANÁLISE DAS METAS FINANCEIRAS ---")

    for meta in metas:

        print(f"\nMeta: {meta['meta']}")
        print(f"Valor necessário: R$ {meta['valor_necessario']:.2f}")
        print(f"Prazo: {meta['prazo']}")
        print(f"Situação do prazo: {meta['situacao_prazo']}")

        if meta["valor_atual"] is not None:

            print(f"Valor atual: R$ {meta['valor_atual']:.2f}")
            print(f"Valor restante: R$ {meta['valor_restante']:.2f}")
            print(f"Progresso: {meta['progresso']:.1f}%")

        else:
            print("Valor atual: Não informado")
            print("Progresso: Não é possível calcular")
