import argparse
import random
import time
from confluent_kafka import Producer

from .config import BOOTSTRAP_SERVERS, VENTAS_TOPIC, TIENDAS, ARTICULOS, PRODUCER_SLEEP_MS, PRODUCER_MAX_EVENTS
from .models import VentaTPVEvent
from .utils import get_logger

logger = get_logger("producer-ventas")


def delivery_report(err, msg):
    if err is not None:
        logger.error(f"ERROR entrega fallida: {err}")
    else:
        logger.info(
            f"OK topic={msg.topic()} partition={msg.partition()} offset={msg.offset()} key={msg.key().decode('utf-8')}"
        )


def build_producer() -> Producer:
    return Producer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "acks": "all",
        "retries": 5,
        "enable.idempotence": False,
        "linger.ms": 10,
        "client.id": "vestamarket-productor-tpv",
    })


def generate_event() -> VentaTPVEvent:
    tienda = random.choice(TIENDAS)
    articulo = random.choice(ARTICULOS)
    cantidad = random.randint(1, 4)
    precio_unitario = random.uniform(12.5, 850.0)
    canal = "ECOMMERCE" if tienda.startswith("ECOMMERCE") else "TIENDA_FISICA"
    return VentaTPVEvent.create(
        id_tienda=tienda,
        id_articulo=articulo,
        cantidad=cantidad,
        importe_total=precio_unitario * cantidad,
        canal=canal,
    )


def main():
    parser = argparse.ArgumentParser(description="Productor TPV VestaMarket para ventas-tpv")
    parser.add_argument("--num-events", type=int, default=PRODUCER_MAX_EVENTS, help="0 = infinito")
    parser.add_argument("--sleep-ms", type=int, default=PRODUCER_SLEEP_MS)
    args = parser.parse_args()

    producer = build_producer()
    total = 0
    logger.info(f"Productor iniciado contra {BOOTSTRAP_SERVERS}, topic={VENTAS_TOPIC}")

    try:
        while args.num_events == 0 or total < args.num_events:
            event = generate_event()
            producer.produce(
                topic=VENTAS_TOPIC,
                key=event.id_tienda.encode("utf-8"),
                value=event.to_json().encode("utf-8"),
                callback=delivery_report,
            )
            producer.poll(0)
            total += 1
            time.sleep(args.sleep_ms / 1000)
    except KeyboardInterrupt:
        logger.warning("Productor detenido manualmente")
    finally:
        logger.info("Flush final del productor")
        producer.flush()


if __name__ == "__main__":
    main()
