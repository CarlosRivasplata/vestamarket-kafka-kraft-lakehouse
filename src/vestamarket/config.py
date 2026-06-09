import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
GOLD_DIR = DATA_DIR / "gold"
LOG_DIR = BASE_DIR / "logs"

BOOTSTRAP_SERVERS = os.getenv("BOOTSTRAP_SERVERS", "kafka-kraft:29092")
VENTAS_TOPIC = os.getenv("VENTAS_TOPIC", "ventas-tpv")
LOGISTICA_TOPIC = os.getenv("LOGISTICA_TOPIC", "logistica-tracking")
ALERTAS_TOPIC = os.getenv("ALERTAS_TOPIC", "alertas-inventario")
CONSUMER_GROUP_ID = os.getenv("CONSUMER_GROUP_ID", "grupo-inventario-vestamarket")
ALERTAS_GROUP_ID = os.getenv("ALERTAS_GROUP_ID", "grupo-alertas-vestamarket")

STOCK_ALERT_THRESHOLD = int(os.getenv("STOCK_ALERT_THRESHOLD", "12"))
PRODUCER_SLEEP_MS = int(os.getenv("PRODUCER_SLEEP_MS", "350"))
PRODUCER_MAX_EVENTS = int(os.getenv("PRODUCER_MAX_EVENTS", "0"))
CONSUMER_PROCESSING_DELAY_MS = int(os.getenv("CONSUMER_PROCESSING_DELAY_MS", "150"))
LAG_MONITOR_INTERVAL_SECONDS = int(os.getenv("LAG_MONITOR_INTERVAL_SECONDS", "10"))

TIENDAS = [
    "TIENDA_MADRID_01",
    "TIENDA_BARCELONA_02",
    "TIENDA_SEVILLA_03",
    "TIENDA_VALENCIA_04",
    "ECOMMERCE_WEB_01",
]

ARTICULOS = [
    "SKU-LAPTOP-001",
    "SKU-MOVIL-002",
    "SKU-TABLET-003",
    "SKU-AURICULAR-004",
    "SKU-SMARTWATCH-005",
]

for directory in [BRONZE_DIR, SILVER_DIR, GOLD_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
