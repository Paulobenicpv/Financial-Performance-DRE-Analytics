from src.etl.extract import extract_sales_data
from src.etl.transform import transform_sales_data
from src.dre.dre_engine import generate_dre


def main():

    print("\n==============================")
    print("DRE - Financial Performance")
    print("==============================\n")

    # Extract
    df = extract_sales_data("data/raw/vendas.csv")

    # Transform
    df = transform_sales_data(df)

    # Generate DRE
    dre = generate_dre(df)

    print("Resultado da DRE:\n")

    for key, value in dre.items():
        print(f"{key}: {int(value):,}")


if __name__ == "__main__":
    main()