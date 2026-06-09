from pathlib import Path
import pandas as pd
from .config import SILVER_DIR, GOLD_DIR


def load_sales() -> pd.DataFrame:
    path = SILVER_DIR / "ventas_tpv_silver.csv"
    if not path.exists():
        return pd.DataFrame(columns=["id_ticket", "id_tienda", "id_articulo", "cantidad", "importe_total", "canal", "timestamp_creacion", "partition", "offset"])
    df = pd.read_csv(path)
    if not df.empty:
        df["timestamp_creacion"] = pd.to_datetime(df["timestamp_creacion"], errors="coerce")
        df["importe_total"] = pd.to_numeric(df["importe_total"], errors="coerce").fillna(0)
        df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce").fillna(0).astype(int)
    return df


def build_kpis(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"ventas": 0, "ingresos": 0, "ticket_medio": 0, "tiendas": 0}
    return {
        "ventas": int(len(df)),
        "ingresos": round(float(df["importe_total"].sum()), 2),
        "ticket_medio": round(float(df["importe_total"].mean()), 2),
        "tiendas": int(df["id_tienda"].nunique()),
    }


def export_summary(df: pd.DataFrame) -> None:
    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    if df.empty:
        return
    df.groupby("id_tienda", as_index=False)["importe_total"].sum().to_csv(GOLD_DIR / "dashboard_ingresos_tienda.csv", index=False)
    df.groupby("id_articulo", as_index=False)["cantidad"].sum().to_csv(GOLD_DIR / "dashboard_unidades_articulo.csv", index=False)
