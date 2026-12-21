
import streamlit as st

from src.analise_financeira import calcular_resumo
from src.analise_metas import analisar_metas
from src.conexao_ia import perguntar_ia


# Configurações da página
st.set_page_config(
    page_title="Meu Assistente Financeiro",
    page_icon="💰",
    layout="wide"
)


# Título da aplicação
st.title("💰 Meu Assistente Financeiro")

st.write(
    "Organize suas finanças, acompanhe seus gastos "
    "e monitore suas metas financeiras."
)


# Obtém os dados financeiros
receitas, despesas, saldo, gastos_categoria = calcular_resumo()

# Obtém a análise das metas financeiras
metas = analisar_metas()

# Indicadores financeiros
st.subheader("Resumo Financeiro")

col1, col2, col3 = st.columns(3)

col1.metric(
    label="Receitas",
    value=f"R$ {receitas:,.2f}"
)

col2.metric(
    label="Despesas",
    value=f"R$ {despesas:,.2f}"
)

col3.metric(
    label="Saldo",
    value=f"R$ {saldo:,.2f}"
)

# Gráfico de despesas por categoria
st.subheader("Despesas por Categoria")

st.bar_chart(gastos_categoria)

# Metas financeiras
st.subheader("Minhas Metas Financeiras")

for meta in metas:

    st.write(f"### {meta['meta']}")

    st.write(
        f"Valor necessário: R$ {meta['valor_necessario']:,.2f}"
    )

    st.write(f"Prazo: {meta['prazo']}")

    st.write(f"Situação: {meta['situacao_prazo']}")

    if meta["valor_atual"] is not None:

        st.write(
            f"Valor atual: R$ {meta['valor_atual']:,.2f}"
        )

        st.progress(meta["progresso"] / 100)

        st.write(
            f"Progresso: {meta['progresso']:.1f}%"
        )

        st.write(
            f"Valor restante: R$ {meta['valor_restante']:,.2f}"
        )

    else:

        st.info(
            "Valor acumulado não informado. "
            "Não é possível calcular o progresso."
        )

    st.divider()


# Área de conversa com o assistente
st.subheader("Converse com seu Assistente Financeiro")

# Inicializa o histórico de mensagens
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Exibe as mensagens anteriores
for mensagem in st.session_state.mensagens:

    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])


# Campo para digitar uma pergunta
pergunta = st.chat_input("Digite sua pergunta financeira...")

if pergunta:

    # Guarda a pergunta do usuário
    st.session_state.mensagens.append({
        "role": "user",
        "content": pergunta
    })

    # Exibe a pergunta
    with st.chat_message("user"):
        st.markdown(pergunta)

    # Consulta a inteligência artificial
    with st.chat_message("assistant"):

        with st.spinner("Analisando suas informações..."):

            resposta = perguntar_ia(pergunta)

            st.markdown(resposta)

    # Guarda a resposta
    st.session_state.mensagens.append({
        "role": "assistant",
        "content": resposta
    })
