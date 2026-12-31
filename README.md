# Data Pilot — Análise Inteligente de Dados com Agentes de IA

Painel interativo de vendas em Python com **Streamlit** e **Plotly**, integrado a um agente conversacional via **OpenRouter** com *function calling*. A regra central do projeto é: **o Python calcula as métricas e a IA apenas explica**, evitando números inventados.

## Origem dos dados

- Base original: `data/Vendas.xlsx`
- Base limpa consumida pela aplicação: `data/vendas_clean.csv` (lida com separador `;` e vírgula decimal)
- Camadas do projeto:
  - `src/prep.py`: limpeza e preparação dos dados
  - `src/metrics.py`: funções de cálculo de métricas (ex.: `carregar_dados`, `receita_total`, `total_pedidos`, `ticket_medio`, `lucro_total`, `margem_lucro`, `receita_por_mes`)
  - `src/agent.py`: integração com o OpenRouter e execução das ferramentas expostas ao modelo
  - `app.py`: interface com dois menus (**Painel** e **Conversa**)

## Como instalar, configurar e rodar

1. Clone o repositório e entre na pasta do projeto:
```bash
git clone https://github.com/gabrielnascimento1/data-pilot.git
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente (copie `.env.example` para `.env` e preencha sua chave da **OpenRouter** apenas no arquivo local `.env`, sem subir para o GitHub):
```env
OPENROUTER_API_KEY=
OPENROUTER_MODEL=openrouter/free
```

4. Execute a aplicação:
```bash
streamlit run app.py
```

## Ferramentas do agente
O agente em `src/agent.py` consulta as funções calculadas em Python (`src/metrics.py`) via *function calling* para responder sem inventar números.

- "Qual foi o faturamento total das vendas?"
- "Quantos pedidos foram registrados na base?"
- "Qual é o ticket médio por venda?"
- "Quanto tivemos de lucro total e qual é a margem percentual?"
- "Me dê um resumo completo dos principais indicadores de vendas."



## Prints do projeto
![Painel Data Pilot](painel-data-pilot.png)
![Conversa Data Pilot](chat-data-pilot.png)
