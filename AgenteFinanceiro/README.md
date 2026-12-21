# 💰 Meu Assistente Financeiro

Projeto desenvolvido como desafio final do Bootcamp DIO, com o objetivo de criar um assistente virtual capaz de auxiliar na organização e no acompanhamento das finanças pessoais utilizando Python e Inteligência Artificial Generativa.

## 🎯 Objetivo

Facilitar a compreensão da situação financeira pessoal por meio de um painel visual e de uma interface conversacional que permite consultar receitas, despesas, gastos por categoria e acompanhar metas financeiras.

## ✨ Funcionalidades

- Visualização de receitas, despesas e saldo do período.
- Gráfico de despesas por categoria.
- Acompanhamento de metas financeiras.
- Cálculo do progresso e do valor restante para a reserva de emergência.
- Identificação de metas com prazo vencido.
- Chat com Inteligência Artificial para responder perguntas sobre os dados financeiros.
- Respostas contextualizadas, respeitando o período dos dados disponíveis.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Pandas:** leitura e processamento dos dados financeiros.
- **Streamlit:** construção da interface web.
- **Matplotlib:** biblioteca de visualização de dados utilizada no projeto.
- **OpenAI API:** integração com modelo de Inteligência Artificial Generativa.
- **JSON e CSV:** armazenamento dos dados utilizados pela aplicação.

## 🧠 Como funciona

A aplicação utiliza uma arquitetura simples, dividida em etapas:

1. Os dados financeiros são carregados a partir de arquivos CSV e JSON.
2. O Python e o Pandas realizam os cálculos financeiros.
3. Os resultados são organizados em um contexto estruturado.
4. O contexto e as instruções do agente são enviados à API da OpenAI.
5. A IA interpreta a pergunta e elabora uma resposta com base nas informações disponíveis.
6. O Streamlit apresenta os indicadores, gráficos, metas e respostas ao usuário.

**Importante:** os cálculos financeiros são realizados pelo Python. A Inteligência Artificial é utilizada para interpretar perguntas e comunicar os resultados, não para inventar ou calcular os valores financeiros.

## 📁 Estrutura do projeto

```text
Meu_Assistente_Financeiro/
│
├── data/
│   ├── transacoes.csv
│   └── perfil_investidor.json
│
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.pdf
│
├── src/
│   ├── __init__.py
│   ├── carregar_dados.py
│   ├── analise_financeira.py
│   ├── analise_metas.py
│   ├── assistente.py
│   ├── contexto.py
│   └── conexao_ia.py
│
├── .env
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado.
- Chave de API da OpenAI.

### 2. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd Meu_Assistente_Financeiro
```

### 3. Criar e ativar o ambiente virtual

No Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar a chave da API

Crie um arquivo `.env` na raiz do projeto e adicione sua chave:

```env
OPENAI_API_KEY=sua_chave_aqui
```

Não compartilhe sua chave de API e não envie o arquivo `.env` para o GitHub.

### 6. Executar a aplicação

```bash
streamlit run app.py
```

A aplicação será aberta no navegador.

## 🧪 Avaliação e testes

Foram realizados seis testes funcionais para avaliar:

- Consulta de receitas e despesas.
- Identificação de gastos por categoria.
- Acompanhamento da reserva de emergência.
- Tratamento de metas sem valor acumulado informado.
- Reconhecimento do período histórico dos dados.
- Respeito aos limites de atuação do assistente.

**Resultado: 6 testes aprovados de 6 realizados (100% de aprovação nos casos avaliados).**

Esse resultado representa exclusivamente os cenários testados durante o desenvolvimento.

## 🔒 Limitações e cuidados

- O projeto utiliza dados fictícios para fins demonstrativos.
- Os dados financeiros disponíveis correspondem a outubro de 2025.
- A aplicação não acessa contas bancárias reais.
- Não realiza pagamentos ou transferências.
- Não fornece recomendações individualizadas de investimentos.
- Não garante resultados financeiros futuros.
- A IA utiliza exclusivamente o contexto disponibilizado pela aplicação.

## 📚 Aprendizados

O desenvolvimento deste projeto permitiu praticar:

- Organização de projetos Python em módulos.
- Leitura e tratamento de arquivos CSV e JSON.
- Manipulação de dados com Pandas.
- Criação de aplicações com Streamlit.
- Integração com API de Inteligência Artificial.
- Construção de prompts e contexto para IA Generativa.
- Separação entre cálculos determinísticos e interpretação por IA.
- Testes funcionais e documentação de projetos.

## 🚀 Possibilidades de evolução

Como possibilidades futuras, o projeto poderá receber:

- Cadastro de receitas e despesas pela interface.
- Filtros por período.
- Persistência dos dados em banco de dados.
- Histórico de evolução das metas.
- Importação de extratos financeiros.

---

**Projeto desenvolvido como parte do Bootcamp DIO.**

*Meu Assistente Financeiro — organização, informação e tecnologia a favor da educação financeira.*