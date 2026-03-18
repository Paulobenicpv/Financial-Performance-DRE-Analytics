def transform_sales_data(df):
    df["lucro_bruto"] = df["receita"] - df["custo"]
    df["despesa_total"] = df["despesa_marketing"] + df["despesa_operacional"]
    df["lucro_operacional"] = df["lucro_bruto"] - df["despesa_total"]
    df["margem"] = df["lucro_operacional"] / df["receita"]
    return df