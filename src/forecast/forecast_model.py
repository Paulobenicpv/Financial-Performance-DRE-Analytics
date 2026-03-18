import pandas as pd
from sklearn.linear_model import LinearRegression

def forecast_revenue(df):
    df = df.sort_values("data")
    df["dias"] = (df["data"] - df["data"].min()).dt.days
    X = df[["dias"]]
    y = df["receita"]
    model = LinearRegression()
    model.fit(X, y)
    next_day = [[df["dias"].max() + 1]]
    forecast = model.predict(next_day)
    return forecast[0]