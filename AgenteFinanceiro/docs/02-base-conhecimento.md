# Base de Conhecimento — Meu Assistente Financeiro

## 1. Objetivo

A base de conhecimento reúne as informações necessárias para que o Meu Assistente Financeiro consiga analisar movimentações financeiras e acompanhar metas pessoais.

Serão utilizadas duas fontes de dados disponibilizadas pela DIO.

## 2. Fontes de dados

### 2.1. transacoes.csv

Arquivo responsável pelo armazenamento das movimentações financeiras.

Campos:
- `data`: data da movimentação.
- `descricao`: descrição da operação.
- `categoria`: categoria financeira.
- `valor`: valor da movimentação.
- `tipo`: entrada ou saída.

Utilização:
- Consulta de receitas e despesas.
- Cálculo de saldo financeiro.
- Análise de gastos por categoria.
- Comparação de movimentações por período.
- Identificação das principais despesas.

### 2.2. perfil_investidor.json

Será utilizada somente a parte relacionada às metas financeiras e à reserva de emergência.

Informações aproveitadas:
- Nome da meta.
- Valor necessário.
- Valor atual da reserva de emergência.
- Prazo estabelecido.

Utilização:
- Consulta de metas financeiras.
- Cálculo do valor restante para atingir uma meta.
- Cálculo do percentual de conclusão quando houver valor acumulado.
- Simulação de economia mensal necessária para atingir uma meta.

As informações de perfil de risco e produtos de investimento não serão utilizadas na primeira versão.

## 3. Fontes descartadas

### historico_atendimento.csv

Não será utilizado, pois o acompanhamento de atendimentos anteriores não faz parte das funcionalidades iniciais.

### produtos_financeiros.json

Não será utilizado, pois o agente não terá como objetivo recomendar ou comparar produtos de investimento.

## 4. Tecnologias de processamento

- Python: execução das regras de negócio e cálculos.
- Pandas: leitura e manipulação do arquivo CSV.
- JSON: leitura das metas financeiras.
- LLM: interpretação das perguntas e elaboração das respostas.

## 5. Regras de utilização dos dados

- O agente deverá utilizar somente informações disponíveis nas fontes de dados.
- Os cálculos financeiros serão realizados em Python.
- O agente deverá informar quando não houver dados suficientes.
- Os períodos das movimentações deverão ser respeitados.
- Metas com prazos vencidos deverão ser identificadas corretamente.
- Valores acumulados não informados não poderão ser presumidos.
- Simulações financeiras deverão apresentar suas premissas.

## 6. Escopo definido

O agente será responsável pelo controle financeiro pessoal e acompanhamento de metas de economia.

Não serão implementadas funcionalidades de recomendação de investimentos, análise de perfil de risco ou operações bancárias na primeira versão.