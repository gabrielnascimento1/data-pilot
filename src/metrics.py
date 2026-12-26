import pandas as pd


def carregar_dados(caminho: str = "data/vendas_clean.csv") -> pd.DataFrame:
    df = pd.read_csv(caminho, sep=";", decimal=",")
    df["faturamento"] = pd.to_numeric(df["faturamento"], errors="coerce").fillna(0.0)
    df["lucro"] = pd.to_numeric(df["lucro"], errors="coerce").fillna(0.0)
    return df


def receita_total(df: pd.DataFrame) -> float:
    return float(df["faturamento"].sum())


def total_pedidos(df: pd.DataFrame) -> int:
    return int(len(df))


def ticket_medio(df: pd.DataFrame) -> float:
    pedidos = total_pedidos(df)
    return receita_total(df) / pedidos if pedidos else 0.0


def lucro_total(df: pd.DataFrame) -> float:
    return float(df["lucro"].sum())


def margem_lucro(df: pd.DataFrame) -> float:
    receita = receita_total(df)
    return (lucro_total(df) / receita) * 100 if receita else 0.0


def receita_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("mes", as_index=False)["faturamento"]
        .sum()
        .sort_values("mes")
    )