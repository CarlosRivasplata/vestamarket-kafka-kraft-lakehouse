#!/usr/bin/env bash
set -e

docker compose down -v
rm -f data/bronze/*.jsonl data/silver/*.csv data/gold/*.csv data/gold/*.json logs/*.log || true
touch data/bronze/.gitkeep data/silver/.gitkeep data/gold/.gitkeep logs/.gitkeep

echo "Proyecto reiniciado. Ejecuta: docker compose up -d --build"
