# Guía de ejecución Docker

## Requisitos

- Docker Desktop o Docker Engine
- Docker Compose v2
- Navegador web para Kafka UI y JupyterLab

No es necesario crear entorno virtual local ni instalar librerías Python en el host.

## Ejecución completa

```bash
docker compose up -d --build
```

## Verificar estado

```bash
docker compose ps
```

## Accesos

| Servicio | URL |
|---|---|
| Kafka UI | http://localhost:8085 |
| JupyterLab | http://localhost:8888 |

Token Jupyter:

```text
vestamarket
```

## Comandos útiles

```bash
docker compose logs -f producer-ventas
docker compose logs -f consumer-inventario
docker compose logs -f lag-monitor
bash scripts/audit_lag.sh
bash scripts/run_stress_test.sh
```

## Parada

```bash
docker compose down
```

## Limpieza total

```bash
docker compose down -v
```
