#!/usr/bin/env bash

# ============================================================
# Script: audit_lag.sh
# Proyecto: vestamarket-kafka-kraft-lakehouse
# Objetivo:
#   Consultar el Consumer Lag del grupo de inventario.
#   Este comando permite ver CURRENT-OFFSET, LOG-END-OFFSET y LAG.
# ============================================================

# Detiene el script si ocurre un error.
set -e

# Servicio Kafka definido en docker-compose.yml.
KAFKA_SERVICE="kafka-kraft"

# Broker visto desde dentro del contenedor kafka-kraft.
# Como el comando se ejecuta dentro de Kafka, localhost sí apunta al broker.
BOOTSTRAP_SERVER="localhost:9092"

# Grupo de consumo solicitado en el caso VestaMarket.
CONSUMER_GROUP="grupo-inventario-vestamarket"

echo "============================================================"
echo "Auditoría de Consumer Lag - VestaMarket S.A."
echo "Servicio Kafka: ${KAFKA_SERVICE}"
echo "Broker: ${BOOTSTRAP_SERVER}"
echo "Grupo: ${CONSUMER_GROUP}"
echo "============================================================"

docker compose exec "${KAFKA_SERVICE}" kafka-consumer-groups \
  --bootstrap-server "${BOOTSTRAP_SERVER}" \
  --describe \
  --group "${CONSUMER_GROUP}"

echo "============================================================"
echo "Auditoría finalizada."
echo "============================================================"