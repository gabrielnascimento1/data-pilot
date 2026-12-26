import pandas as pd


def preparar_dados(
    caminho_entrada: str = "data/Vendas.xlsx",
    caminho_saida: str = "data/vendas_clean.csv",
) -> pd.DataFrame:
    df = pd.read_excel(caminho_entrada, sheet_name="Vendas")

    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df["dia"] = pd.to_datetime(df["dia"])

    for col in ["sku", "tipo", "marca", "loja", "tipo_vendedor"]:
        df[col] = df[col].astype(str).str.strip()

    df = df.drop_duplicates()
    df["mes"] = df["dia"].dt.to_period("M").astype(str)

    df.to_csv(caminho_saida, sep=";", decimal=",", index=False)
    print(f"Dados limpos salvos em {caminho_saida} ({len(df)} linhas).")
    return df


if __name__ == "__main__":
    preparar_dados()