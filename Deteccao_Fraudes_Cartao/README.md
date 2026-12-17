# Detecção de Fraudes em Cartões de Crédito

## Sobre o projeto

Este projeto foi desenvolvido como parte dos estudos do Bootcamp da DIO, com o objetivo de aplicar conceitos de Ciência de Dados e Machine Learning na identificação de possíveis fraudes em transações realizadas com cartões de crédito.

O trabalho utiliza uma base de dados pública e desbalanceada, na qual as transações fraudulentas representam uma pequena parcela do total. O desafio é desenvolver modelos capazes de identificar essas ocorrências sem considerar apenas a acurácia como critério de avaliação.

## Base de dados

A base utilizada foi disponibilizada pelo TensorFlow:

[Credit Card Fraud Detection Dataset](https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv)

- Total de registros: 284.807 transações.
- Total de variáveis: 31.
- `Class = 0`: transação legítima.
- `Class = 1`: transação fraudulenta.

As variáveis `V1` a `V28` são componentes transformados por PCA. A variável `Amount` representa o valor da transação e `Time` representa o tempo decorrido.

A distribuição das classes é bastante desbalanceada:

- Transações legítimas: 99,8273%.
- Transações fraudulentas: 0,1727%.

## Etapas desenvolvidas

1. Carregamento e análise exploratória da base de dados.
2. Identificação do desbalanceamento entre as classes.
3. Tratamento da variável `Amount` com transformação logarítmica (`log1p`).
4. Divisão dos dados em conjuntos de treinamento e teste, utilizando estratificação.
5. Padronização das variáveis com `StandardScaler`.
6. Treinamento e comparação de três modelos:
   - Regressão Logística;
   - Random Forest;
   - XGBoost.
7. Avaliação por meio de relatório de classificação, ROC AUC e Average Precision.
8. Construção de um Pipeline com padronização e XGBoost.
9. Avaliação de diferentes limiares de classificação (0,5 e 0,3).
10. Otimização de hiperparâmetros utilizando `GridSearchCV`, com Recall como métrica de seleção.
11. Análise da importância das variáveis.
12. Utilização de SHAP para interpretar a influência das variáveis nas previsões.

## Resultados

Na comparação inicial dos modelos, o XGBoost apresentou os melhores resultados gerais para a identificação de fraudes:

| Métrica | Resultado |
|---|---:|
| Recall da classe fraude | 82,65% |
| Precision da classe fraude | 87,10% |
| F1-score da classe fraude | 84,82% |
| ROC AUC | 0,9726 |
| Average Precision | 0,8791 |

Após a otimização com `GridSearchCV`, os melhores parâmetros encontrados foram:

- Learning rate: 0,05
- Max depth: 3
- N estimators: 100
- Recall médio na validação cruzada: 87,82%

No conjunto de teste, o modelo otimizado apresentou:

| Limiar | Recall (fraude) | Precision (fraude) |
|---|---:|---:|
| 0,5 | 89,80% | 10,24% |
| 0,3 | 92,86% | 4,43% |

A redução do limiar aumentou a capacidade de identificar fraudes, mas também elevou a quantidade de transações legítimas classificadas incorretamente como fraudulentas.

Esse resultado demonstra a importância de avaliar o equilíbrio entre Recall e Precision em problemas com classes desbalanceadas.

## Importância das variáveis e SHAP

A análise de importância do XGBoost e a interpretação com SHAP destacaram a variável `V14` como uma das mais relevantes para as previsões.

Na análise SHAP, utilizando uma amostra de 500 transações do conjunto de teste, as variáveis com maior contribuição média absoluta foram:

1. V14
2. V4
3. V10
4. V12
5. V8

Como as variáveis `V1` a `V28` são componentes transformados por PCA, não é possível atribuir diretamente a elas um significado comercial sem informações adicionais sobre os dados originais.

## Tecnologias e bibliotecas

- Python
- Google Colab
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- SHAP

## Como executar

O projeto pode ser aberto diretamente no Google Colab.

1. Acesse o notebook `deteccao_fraudes_cartao.ipynb`.
2. Abra o arquivo no Google Colab.
3. Execute as células na ordem apresentada.
4. A base de dados será carregada diretamente da URL disponibilizada pelo TensorFlow, sem necessidade de download manual.

## Conclusão

O projeto permitiu aplicar conceitos de preparação de dados, treinamento de modelos de Machine Learning, avaliação de classificadores e interpretação de resultados.

Um dos principais aprendizados foi compreender que, em problemas altamente desbalanceados, a acurácia isolada não é suficiente para avaliar a qualidade de um modelo.

Também foi possível observar como a alteração do limiar de classificação influencia o equilíbrio entre a identificação de fraudes e a ocorrência de falsos positivos.

Este trabalho faz parte da minha jornada de aprendizado em Ciência de Dados, Python e Inteligência Artificial.