def generate_dre(df):
    dre = {
        "Receita Bruta": df["receita"].sum(),
        "Custo dos Produtos": df["custo"].sum(),
        "Lucro Bruto": df["lucro_bruto"].sum(),
        "Despesas Marketing": df["despesa_marketing"].sum(),
        "Despesas Operacionais": df["despesa_operacional"].sum(),
        "Lucro Operacional": df["lucro_operacional"].sum()
    }
    return dre