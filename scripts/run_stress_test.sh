#!/usr/bin/env bash
set -e

echo "[1/5] Asegurando servicios arriba..."
docker compose up -d --build

echo "[2/5] Deteniendo consumer-inventario para generar lag artificial..."
docker compose stop consumer-inventario

echo "[3/5] Aumentando intensidad del productor durante 30 segundos..."
docker compose up -d --scale producer-ventas=1 producer-ventas
sleep 30

echo "[4/5] Midiendo lag acumulado..."
docker compose exec kafka-kraft kafka-consumer-groups.sh \
  --bootstrap-server kafka-kraft:29092 \
  --describe \
  --group grupo-inventario-vestamarket || true

echo "[5/5] Reactivando consumer-inventario..."
docker compose start consumer-inventario

echo "Prueba completada. Revisa logs: docker compose logs -f consumer-inventario"
