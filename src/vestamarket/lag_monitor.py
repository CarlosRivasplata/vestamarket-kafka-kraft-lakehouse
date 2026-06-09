import time
from confluent_kafka import Consumer, TopicPartition
from .config import BOOTSTRAP_SERVERS, CONSUMER_GROUP_ID, VENTAS_TOPIC, LAG_MONITOR_INTERVAL_SECONDS, GOLD_DIR
from .utils import get_logger

logger = get_logger("lag-monitor")


def main():
    consumer = Consumer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "group.id": f"{CONSUMER_GROUP_ID}-lag-monitor",
        "enable.auto.commit": False,
    })
    path = GOLD_DIR / "consumer_lag_gold.csv"
    if not path.exists():
        path.write_text("timestamp,topic,partition,committed_offset,log_end_offset,lag\n", encoding="utf-8")

    logger.info(f"Monitor de lag iniciado para grupo={CONSUMER_GROUP_ID}, topic={VENTAS_TOPIC}")
    try:
        while True:
            metadata = consumer.list_topics(VENTAS_TOPIC, timeout=10)
            partitions = metadata.topics[VENTAS_TOPIC].partitions.keys()
            rows = []
            for p in partitions:
                tp = TopicPartition(VENTAS_TOPIC, p)
                low, high = consumer.get_watermark_offsets(tp, timeout=10)
                committed = consumer.committed([tp], timeout=10)[0].offset
                if committed < 0:
                    committed = 0
                lag = max(high - committed, 0)
                rows.append((p, committed, high, lag))

            total_lag = sum(r[3] for r in rows)
            logger.info(f"Lag total={total_lag} detalle={rows}")
            ts = int(time.time())
            with path.open("a", encoding="utf-8") as f:
                for p, committed, high, lag in rows:
                    f.write(f"{ts},{VENTAS_TOPIC},{p},{committed},{high},{lag}\n")
            time.sleep(LAG_MONITOR_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        logger.warning("Monitor detenido")
    finally:
        consumer.close()


if __name__ == "__main__":
    main()
