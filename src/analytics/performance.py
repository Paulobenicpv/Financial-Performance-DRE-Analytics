def product_performance(df):
    result = df.groupby("produto").agg(
        receita_total=("receita", "sum"),
        lucro_total=("lucro_operacional", "sum"),
        margem_media=("margem", "mean")
    )
    return result