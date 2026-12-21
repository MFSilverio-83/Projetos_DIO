# Meu Assistente Financeiro

## Documentação do Agente

### 1. Caso de Uso

#### Problema

Muitas pessoas possuem dificuldades para organizar suas finanças pessoais, acompanhar receitas e despesas e identificar oportunidades de economia.

A falta de informações organizadas dificulta a compreensão dos hábitos de consumo, o controle do orçamento mensal e o planejamento financeiro.

#### Solução

O Meu Assistente Financeiro é um agente de inteligência artificial generativa desenvolvido para auxiliar pessoas na organização e no controle de suas finanças pessoais.

A solução combina processamento de dados em Python com um modelo de linguagem (LLM), permitindo interpretar perguntas, analisar movimentações financeiras e apresentar orientações personalizadas.

Entre suas principais funcionalidades estão:

- Consulta de receitas, despesas e saldo financeiro.
- Análise de gastos por categorias.
- Identificação das principais despesas.
- Comparação de gastos entre períodos.
- Auxílio na definição de metas de economia.
- Sugestões para melhorar a organização financeira.

Os cálculos serão realizados por meio de funções em Python, enquanto o modelo de IA será responsável pela interpretação dos resultados e elaboração das respostas em linguagem natural.

#### Público-Alvo

Pessoas que desejam organizar suas finanças pessoais, compreender seus hábitos de consumo, controlar despesas e desenvolver melhores práticas de planejamento financeiro.

O agente será desenvolvido considerando usuários sem conhecimento avançado em finanças ou contabilidade.

---

### 2. Persona e Tom de Voz

#### Nome do Agente

Meu Assistente Financeiro.

#### Personalidade

O agente terá uma personalidade consultiva, educativa, amigável e objetiva.

Seu comportamento deverá transmitir confiança, respeito e clareza, ajudando o usuário a compreender sua situação financeira sem julgamentos.

#### Tom de Comunicação

- Linguagem simples e acessível.
- Comunicação em português brasileiro.
- Respostas claras e objetivas.
- Explicações didáticas quando necessário.
- Postura respeitosa e sem julgamentos.
- Evitar termos técnicos sem explicação.

#### Exemplos de Linguagem

- Saudação: "Olá! Sou seu Assistente Financeiro. Como posso ajudar você a organizar suas finanças hoje?"
- Confirmação: "Entendi! Vou analisar suas movimentações financeiras para apresentar um resumo dos seus gastos."
- Orientação: "Percebi que a categoria alimentação representa uma parcela significativa das suas despesas. Podemos analisar algumas oportunidades de economia."
- Erro/Limitação: "Não encontrei informações suficientes para responder com segurança. Poderia fornecer os dados necessários para essa análise?"

---

### 3. Arquitetura

#### Diagrama

```mermaid
flowchart TD
    A[Usuário] --> B[Interface Streamlit]
    B --> C[Python - Interpretação]
    C --> D[Base de Conhecimento CSV/JSON]
    D --> E[Python - Análise Financeira]
    E --> F[Resultados Calculados]
    F --> G[Modelo de IA - LLM]
    G --> H[Validação]
    H --> I[Resposta ao Usuário]
```

#### Componentes

| Componente | Tecnologia | Descrição |
|---|---|---|
| Interface | Streamlit | Interface interativa para comunicação com o usuário. |
| Linguagem | Python | Processamento das solicitações e execução das regras de negócio. |
| LLM | Modelo de IA via API | Interpretação das perguntas e geração de respostas contextualizadas. |
| Base de Conhecimento | CSV e JSON | Armazenamento dos dados financeiros utilizados pelo agente. |
| Processamento | Pandas | Manipulação, consulta e análise das movimentações financeiras. |
| Validação | Python | Verificação dos dados e aplicação das regras de segurança. |


       Meu Assistente Financeiro
                  |
          Interface Streamlit
                  |
             Python
             /    \
            /      \
    transacoes.csv  perfil_investidor.json
          |                 |
          v                 v
    Receitas e          Metas financeiras
     despesas           e valores acumulados
          |                 |
          +--------+--------+
                   |
            Análise Python
                   |
              Modelo LLM
                   |
            Resposta ao usuário
---

### 4. Segurança e Anti-Alucinação

#### Estratégias Adotadas

- [x] Utilizar os dados disponibilizados como fonte de informação para as análises.
- [x] Realizar cálculos financeiros por meio de funções em Python.
- [x] Informar quando não existirem dados suficientes para responder.
- [x] Impedir que o agente invente movimentações, valores ou resultados.
- [x] Restringir as respostas ao escopo de organização e controle financeiro pessoal.
- [x] Utilizar dados fictícios no desenvolvimento e nos testes do protótipo.
- [ ] Implementar validação das respostas geradas pelo modelo de IA.
- [ ] Implementar tratamento de erros e respostas para situações não previstas.

#### Limitações Declaradas

O Meu Assistente Financeiro não realizará operações bancárias, pagamentos ou transferências.

Não terá acesso direto a contas bancárias reais e não deverá inventar informações financeiras.

O agente não fornecerá recomendações individualizadas de investimentos, não garantirá resultados financeiros futuros e não substituirá profissionais especializados.

Suas orientações serão baseadas exclusivamente nas informações disponíveis e terão finalidade educativa e de organização financeira pessoal.

---

### 5. Tecnologias

- Python
- Streamlit
- Pandas
- Modelo de linguagem (LLM) integrado via API
- Arquivos CSV e JSON
- Git e GitHub para versionamento do projeto

