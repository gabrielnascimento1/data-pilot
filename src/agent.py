import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import pandas as pd

from src import metrics

load_dotenv()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "obter_receita_total",
            "description": "Retorna o faturamento (receita) total das vendas.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "obter_total_pedidos",
            "description": "Retorna a quantidade total de vendas/pedidos registrados.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "obter_ticket_medio",
            "description": "Retorna o ticket médio (faturamento total dividido pelo número de vendas).",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "obter_lucro_total",
            "description": "Retorna o lucro total das vendas.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "obter_margem_lucro",
            "description": "Retorna a margem de lucro percentual (lucro / faturamento * 100).",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
]


def _executar_ferramenta(nome: str, df: pd.DataFrame) -> dict:
    if nome == "obter_receita_total":
        return {"receita_total": round(metrics.receita_total(df), 2)}
    if nome == "obter_total_pedidos":
        return {"total_pedidos": metrics.total_pedidos(df)}
    if nome == "obter_ticket_medio":
        return {"ticket_medio": round(metrics.ticket_medio(df), 2)}
    if nome == "obter_lucro_total":
        return {"lucro_total": round(metrics.lucro_total(df), 2)}
    if nome == "obter_margem_lucro":
        return {"margem_lucro_pct": round(metrics.margem_lucro(df), 2)}
    return {"erro": f"Ferramenta desconhecida: {nome}"}


def responder_pergunta(pergunta: str, df: pd.DataFrame) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    model = os.getenv("OPENROUTER_MODEL", "openrouter/free")

    if not api_key:
        return "Configure OPENROUTER_API_KEY no arquivo .env antes de usar o chat."

    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    messages = [
        {
            "role": "system",
            "content": (
                "Você é o assistente do Data Pilot. Responda em português de forma curta e objetiva. "
                "Nunca invente números: use sempre as ferramentas fornecidas para obter métricas."
            ),
        },
        {"role": "user", "content": pergunta},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        messages.append(msg)
        for call in msg.tool_calls:
            nome_func = call.function.name
            resultado = _executar_ferramenta(nome_func, df)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(resultado, ensure_ascii=False),
                }
            )

        segunda = client.chat.completions.create(
            model=model,
            messages=messages,
        )
        return segunda.choices[0].message.content or "Sem resposta do modelo."

    return msg.content or "Sem resposta do modelo."