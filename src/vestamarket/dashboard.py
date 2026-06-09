from .kdd_pipeline import load_sales, build_kpis, export_summary


def main():
    df = load_sales()
    export_summary(df)
    print("KPIs VestaMarket")
    print(build_kpis(df))
    print("Archivos generados en data/gold")


if __name__ == "__main__":
    main()
