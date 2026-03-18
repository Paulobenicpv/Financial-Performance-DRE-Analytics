def financial_kpis(df):
    receita = df["receita"].sum()
    lucro = df["lucro_operacional"].sum()
    margem = lucro / receita
    ticket_medio = receita / len(df)
    return {
        "receita_total": receita,
        "lucro_total": lucro,
        "margem": margem,
        "ticket_medio": ticket_medio
    }