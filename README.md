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
   git clone [https://github.com/SEU_USUARIO/data-pilot.git](https://github.com/SEU_USUARIO/data-pilot.git)
   cd data-pilot