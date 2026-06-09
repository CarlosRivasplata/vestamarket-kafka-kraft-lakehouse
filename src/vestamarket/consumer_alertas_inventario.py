from confluent_kafka import Consumer, KafkaError
from .config import BOOTSTRAP_SERVERS, ALERTAS_TOPIC, ALERTAS_GROUP_ID, BRONZE_DIR
from .utils import get_logger, append_jsonl, safe_json_loads

logger = get_logger("consumer-alertas")


def main():
    consumer = Consumer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "group.id": ALERTAS_GROUP_ID,
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
        "client.id": "vestamarket-consumidor-alertas",
    })
    consumer.subscribe([ALERTAS_TOPIC])
    path = BRONZE_DIR / "alertas_inventario_bronze.jsonl"
    logger.info(f"Consumidor de alertas iniciado topic={ALERTAS_TOPIC}")

    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                if msg.error().code() != KafkaError._PARTITION_EOF:
                    logger.error(msg.error())
                continue
            event = safe_json_loads(msg.value())
            event["partition"] = msg.partition()
            event["offset"] = msg.offset()
            append_jsonl(path, event)
            consumer.commit(message=msg, asynchronous=False)
            logger.warning(
                f"ALERTA {event['severidad']} articulo={event['id_articulo']} stock={event['stock_estimado']} offset={msg.offset()}"
            )
    except KeyboardInterrupt:
        logger.warning("Consumidor de alertas detenido")
    finally:
        consumer.close()


if __name__ == "__main__":
    main()
