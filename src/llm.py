import json
import os
#from collections.abc import Callable
from decimal import Decimal
#from typing import Any

import pandas as pd
from dotenv import load_dotenv
from openrouter import OpenRouter

from metrics import (
    clientes_unicos,
    pedidos_concluidos,
    receita_por_mes,
    receita_total,
    taxa_cancelamento,
    ticket_medio,
    total_pedidos,
    produtos_vendidos,
)
DEFAULT_MODEL="nvidia/nemotron-3.5-super-vl:free"

def build_data_context(df: pd.DataFrame):
    receita_mes = receita_por_mes(df).to_dict(orient="records")
    return {
        "pedidos_concluidos": len(pedidos_concluidos(df)),
        "receita_total": receita_total(df),
        "total_pedidos": total_pedidos(df),
        "produtos_vendidos": produtos_vendidos(df),
        "clientes_unicos": clientes_unicos(df),
        "ticket_medio": ticket_medio(df),
        "taxa_cancelamento": taxa_cancelamento(df),
        "receita_mensal": receita_mes,
    }

def build_prompt(question: str, data_context: dict[str, object]) -> str:
    data = json.dumps(data_context, ensure_ascii=False, default=_json_default)
    return f"""Você é um assistente de análise de vendas. Responda em português do Brasil, com clareza e sem inventar dados. Use somente as métricas calculadas abaixo. Se os dados não forem suficientes para responder, informe isso.
    
    Pergunta: {question}
    Métricas calculadas: {data}"""

def ask_openrouter(question: str, df: pd.DataFrame):
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    print("KEY carregada:", bool(os.getenv("OPENROUTER_API_KEY")))
    if not api_key:
        return "Defina OPENROUTER_API_KEY para conversar com os dados."

    try:
        with OpenRouter(api_key=api_key) as client:
            response = client.chat.send(
                model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
                messages=[
                    {
                        "role": "user",
                        "content": build_prompt(
                            question,
                            build_data_context(df),
                        ),
                    }
                ],
            )

        content = response.choices[0].message.content
        if isinstance(content, str):
            return content

        return "O modelo não retornou uma resposta válida. Tente novamente."

    except Exception as exc:
        print(exc)
        return "Não foi possível conectar ao OpenRouter. Tente novamente."

def _json_default(value: object):
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"Unsupported value: {type(value).__name__}")