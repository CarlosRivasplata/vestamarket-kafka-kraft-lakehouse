#!/usr/bin/env bash

# ============================================================
# Script: create_topics.sh
# Proyecto: vestamarket-kafka-kraft-lakehouse
# Objetivo:
#   Crear los topics Kafka requeridos por el caso VestaMarket S.A.
#
# Topics:
#   1. ventas-tpv
#   2. logistica-tracking
#   3. alertas-inventario
#
# Este script se ejecuta dentro del contenedor topic-init.
# ============================================================

# Detiene el script si ocurre cualquier error.
# Esto es importante porque Docker Compose necesita saber si la creación falló.
set -e

# Dirección del broker Kafka.
# Por defecto usa kafka-kraft:29092, que es la dirección correcta dentro de Docker.
# También permite sobrescribirla desde docker-compose.yml con BOOTSTRAP_SERVERS.
BOOTSTRAP="${BOOTSTRAP_SERVERS:-kafka-kraft:29092}"

# Número máximo de intentos para esperar a que Kafka responda.
MAX_RETRIES=60

# Tiempo de espera entre intentos.
SLEEP_SECONDS=2

echo "============================================================"
echo "Inicializador de topics Kafka - VestaMarket S.A."
echo "Broker Kafka: ${BOOTSTRAP}"
echo "============================================================"

# ------------------------------------------------------------
# Espera activa hasta que Kafka esté realmente disponible.
# Aunque el contenedor Kafka esté healthy, puede tardar unos segundos
# en aceptar comandos administrativos.
# ------------------------------------------------------------
echo "Esperando a que Kafka KRaft esté disponible..."

for i in $(seq 1 "${MAX_RETRIES}"); do
  if kafka-broker-api-versions --bootstrap-server "${BOOTSTRAP}" >/dev/null 2>&1; then
    echo "Kafka disponible en ${BOOTSTRAP}"
    break
  fi

  echo "Kafka aún no responde... intento ${i}/${MAX_RETRIES}"
  sleep "${SLEEP_SECONDS}"

  # Si llega al último intento, termina con error.
  if [ "${i}" -eq "${MAX_RETRIES}" ]; then
    echo "ERROR: Kafka no estuvo disponible después de $((MAX_RETRIES * SLEEP_SECONDS)) segundos."
    exit 1
  fi
done

# ------------------------------------------------------------
# Función reutilizable para crear topics.
# Parámetros:
#   $1 = nombre del topic
#   $2 = número de particiones
#   $3 = factor de replicación
# ------------------------------------------------------------
create_topic() {
  local topic_name="$1"
  local partitions="$2"
  local replication_factor="$3"

  echo "Creando/verificando topic: ${topic_name}"
  echo "  Particiones: ${partitions}"
  echo "  Factor de replicación: ${replication_factor}"

  kafka-topics --bootstrap-server "${BOOTSTRAP}" \
    --create \
    --if-not-exists \
    --topic "${topic_name}" \
    --partitions "${partitions}" \
    --replication-factor "${replication_factor}"
}

# ------------------------------------------------------------
# Creación de topics solicitados en el caso VestaMarket.
# ------------------------------------------------------------

# Topic crítico de ventas.
# Clave de particionado esperada: id_tienda.
# Particiones requeridas: 6.
# Garantía esperada en productor: At-Least-Once con acks=all.
create_topic "ventas-tpv" 6 1

# Topic de logística y tracking.
# Clave de particionado esperada: id_pedido.
# Particiones requeridas: 4.
create_topic "logistica-tracking" 4 1

# Topic derivado para alertas de inventario.
# Clave de particionado esperada: id_articulo.
# Particiones requeridas: 2.
create_topic "alertas-inventario" 2 1

# ------------------------------------------------------------
# Listado final de topics.
# Sirve como evidencia para logs y validación del proyecto.
# ------------------------------------------------------------
echo "============================================================"
echo "Topics creados/listados correctamente:"
echo "============================================================"

kafka-topics --bootstrap-server "${BOOTSTRAP}" --list

echo "============================================================"
echo "Inicialización de topics finalizada correctamente."
echo "============================================================"
