# DataPilot
Desafio de Projeto para conclusão do curso DIO "Santander - Dados com Python e IA".
Painel de vendas em Python com um chat que responde perguntas em português sobre os dados. A regra do projeto é: **o Python calcula, a IA só explica**.

## O que o projeto faz

- Limpa os dados de vendas com pandas.
- Mostra um painel com receita total, pedidos, ticket médio, receita por mês e categorias mais vendidas, com filtro por categoria.
- Tem um chat em que o modelo de linguagem escolhe qual função chamar para responder.

## De onde vêm os dados

O arquivo `data/sales.csv` contém dados fictícios, gerados por IA, obtidos do repositório [namaca/data-pilot](https://github.com/namaca/data-pilot).

## Tecnologias

Python, pandas, Streamlit, Plotly e OpenRouter (API de modelos de linguagem).

## Como instalar

Na pasta do projeto (comandos para Windows):

```
python -m venv .venv
.venv\Scripts\activate
pip install pandas streamlit plotly python-dotenv openrouter
```

## Como configurar o `.env`

1. Crie uma conta no [OpenRouter](https://openrouter.ai) e gere uma chave.
2. Copie o arquivo `.env.example` para `.env`.
3. Preencha:

``
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

Nos testes, usei o modelo `nvidia/nemotron-3.5-super-vl:free`. Para usá-lo, coloque esse nome em `OPENROUTER_MODEL`. Se trocar de modelo, confira no OpenRouter se ele suporta chamada de ferramentas.

O `.env` não deve ser enviado ao GitHub.

## Como rodar

```
python src/preprocess.py
streamlit run src/app.py
```

O primeiro comando gera o CSV limpo. O segundo abre o app.

## Ferramentas que o modelo pode chamar

| Ferramenta | O que devolve |
|---|---|
| `sales_summary` | Pedidos, receita total, produtos vendidos, clientes únicos e ticket médio |
| `monthly_revenue` | Receita por mês |
| `cancellation_rate` | Taxa de cancelamento |
| `daily_revenue` | Receita por dia |
| `top_categories` | Categorias mais vendidas, por quantidade |

O modelo gratuito tem limite de uso, então uma resposta pode falhar. Nesse caso, tente novamente.

## Melhorias que fiz

O projeto base foi desenvolvido a partir das aulas do curso. Acrescentei:

- **Nova métrica e nova ferramenta no chat (receita diária):** criei a função `receita_diaria` em `metrics.py` e a ferramenta `daily_revenue`, para perguntar à IA a receita de um dia. Exemplo: "Qual foi a receita em 2025-01-02?"
- **Novo gráfico (categorias mais vendidas):** criei a função `categorias_mais_vendidas` e um gráfico de barras no painel. O chat também consulta esse resultado pela ferramenta `top_categories`.
