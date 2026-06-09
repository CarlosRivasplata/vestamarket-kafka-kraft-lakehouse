import time
from collections import defaultdict
from confluent_kafka import Consumer, Producer, KafkaError

from .config import (
    BOOTSTRAP_SERVERS, VENTAS_TOPIC, ALERTAS_TOPIC, CONSUMER_GROUP_ID,
    STOCK_ALERT_THRESHOLD, CONSUMER_PROCESSING_DELAY_MS, BRONZE_DIR, SILVER_DIR, GOLD_DIR
)
from .models import AlertaInventarioEvent
from .utils import get_logger, append_jsonl, safe_json_loads

logger = get_logger("consumer-inventario")


def build_consumer() -> Consumer:
    return Consumer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "group.id": CONSUMER_GROUP_ID,
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
        "client.id": "vestamarket-consumidor-inventario",
    })


def build_alert_producer() -> Producer:
    return Producer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "acks": "all",
        "retries": 5,
        "client.id": "vestamarket-productor-alertas",
    })


def main():
    consumer = build_consumer()
    alert_producer = build_alert_producer()
    consumer.subscribe([VENTAS_TOPIC])

    ingresos_por_tienda = defaultdict(float)
    unidades_por_articulo = defaultdict(int)
    stock_estimado = defaultdict(lambda: 50)
    processed = 0

    bronze_path = BRONZE_DIR / "ventas_tpv_bronze.jsonl"
    silver_path = SILVER_DIR / "ventas_tpv_silver.csv"
    gold_path = GOLD_DIR / "kpis_inventario_gold.csv"

    if not silver_path.exists():
        silver_path.write_text("id_ticket,id_tienda,id_articulo,cantidad,importe_total,canal,timestamp_creacion,partition,offset\n", encoding="utf-8")
    if not gold_path.exists():
        gold_path.write_text("metrica,clave,valor\n", encoding="utf-8")

    logger.info(f"Consumidor iniciado. Grupo={CONSUMER_GROUP_ID}, topic={VENTAS_TOPIC}")

    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                if msg.error().code() != KafkaError._PARTITION_EOF:
                    logger.error(f"Error Kafka: {msg.error()}")
                continue

            event = safe_json_loads(msg.value())
            event["partition"] = msg.partition()
            event["offset"] = msg.offset()

            # Bronze: evento crudo + metadatos Kafka. Log inmutable.
            append_jsonl(bronze_path, event)

            # Silver: vista tabular para análisis.
            with silver_path.open("a", encoding="utf-8") as f:
                f.write(
                    f"{event['id_ticket']},{event['id_tienda']},{event['id_articulo']},{event['cantidad']},"
                    f"{event['importe_total']},{event['canal']},{event['timestamp_creacion']},{event['partition']},{event['offset']}\n"
                )

            ingresos_por_tienda[event["id_tienda"]] += float(event["importe_total"])
            unidades_por_articulo[event["id_articulo"]] += int(event["cantidad"])
            stock_estimado[event["id_articulo"]] -= int(event["cantidad"])
            processed += 1

            # Gold: KPIs sencillos actualizados como evidencia académica.
            with gold_path.open("w", encoding="utf-8") as f:
                f.write("metrica,clave,valor\n")
                for tienda, total in ingresos_por_tienda.items():
                    f.write(f"ingresos_por_tienda,{tienda},{round(total, 2)}\n")
                for articulo, unidades in unidades_por_articulo.items():
                    f.write(f"unidades_vendidas,{articulo},{unidades}\n")
                for articulo, stock in stock_estimado.items():
                    f.write(f"stock_estimado,{articulo},{stock}\n")

            # Topic derivado de alertas-inventario.
            articulo = event["id_articulo"]
            if stock_estimado[articulo] <= STOCK_ALERT_THRESHOLD:
                alerta = AlertaInventarioEvent.create(
                    id_articulo=articulo,
                    stock_estimado=stock_estimado[articulo],
                    umbral_seguridad=STOCK_ALERT_THRESHOLD,
                    motivo="Stock por debajo del umbral de seguridad tras ventas TPV"
                )
                alert_producer.produce(
                    ALERTAS_TOPIC,
                    key=articulo.encode("utf-8"),
                    value=alerta.to_json().encode("utf-8")
                )
                alert_producer.poll(0)

            time.sleep(CONSUMER_PROCESSING_DELAY_MS / 1000)

            # Commit manual después del procesamiento exitoso: garantía at-least-once.
            consumer.commit(message=msg, asynchronous=False)
            logger.info(
                f"Procesado id_ticket={event['id_ticket']} tienda={event['id_tienda']} "
                f"partition={msg.partition()} offset={msg.offset()} commit=manual_ok total={processed}"
            )
    except KeyboardInterrupt:
        logger.warning("Consumidor detenido manualmente")
    finally:
        alert_producer.flush()
        consumer.close()


if __name__ == "__main__":
    main()
