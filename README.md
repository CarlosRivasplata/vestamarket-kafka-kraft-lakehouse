# VestaMarket Kafka KRaft Lakehouse

**Proyecto:** `vestamarket-kafka-kraft-dockerized`  
**Caso:** Ingesta inmutable en VestaMarket S.A.  
**Rol simulado:** Data Engineer / Big Data Engineer  
**Modo de ejecución:** 100% Docker Compose. No es necesario instalar dependencias Python localmente.

## 1. Contexto empresarial

VestaMarket S.A. es una empresa multinacional del sector retail con 450 tiendas físicas, comercio electrónico y centros logísticos automatizados con sensores IoT. Tras una campaña de Black Friday, su arquitectura monolítica y acoplada basada en REST, polling e inserciones directas sobre bases relacionales provocó bloqueos, pérdida de transacciones, desincronización de stock y pérdida de trazabilidad histórica.

La solución propuesta consiste en migrar hacia una **Arquitectura Orientada a Eventos (EDA)** utilizando **Apache Kafka en modo KRaft**, sin ZooKeeper, para desacoplar productores y consumidores, preservar un log inmutable y monitorizar el retraso de lectura mediante **Consumer Lag**.

## 2. Objetivos del proyecto

1. Desplegar Kafka 3.x en modo **KRaft** mediante Docker Compose, sin ZooKeeper.
2. Crear los tópicos de negocio:
   - `ventas-tpv`
   - `logistica-tracking`
   - `alertas-inventario`
3. Implementar un productor Python que simule ventas TPV de tiendas físicas y e-commerce.
4. Garantizar fiabilidad financiera mediante `acks=all` y `retries=5`.
5. Usar `id_tienda` como clave de particionado para asegurar orden por tienda.
6. Implementar un consumidor de inventario con `enable.auto.commit=False` y commit manual después del procesamiento exitoso.
7. Simular Consumer Lag deteniendo consumidores mientras el productor sigue generando eventos.
8. Persistir eventos en capas estilo Lakehouse: Bronze, Silver y Gold.
9. Incluir notebook KDD con dashboard e interpretaciones de negocio.
10. Preparar el repositorio para GitHub con documentación técnica completa.

## 3. Stack tecnológico

| Componente | Uso |
|---|---|
| Docker Compose | Orquestación local completa |
| Apache Kafka KRaft | Broker de eventos sin ZooKeeper |
| Python 3.11 | Productores, consumidores, monitor y análisis |
| confluent-kafka | Cliente Kafka de alto rendimiento |
| Pandas / Matplotlib / Plotly | Análisis KDD y dashboard |
| JupyterLab | Notebook dockerizado |
| Kafka UI | Visualización opcional de topics, particiones y consumer groups |

## 4. Arquitectura general

```mermaid
flowchart LR
    TPV[TPV tiendas / e-commerce] --> P[producer-ventas]
    P -->|key=id_tienda| K[(Kafka KRaft)]
    K --> T1[ventas-tpv]
    T1 --> C[consumer-inventario]
    C --> B[(Bronze JSONL)]
    C --> S[(Silver CSV)]
    C --> G[(Gold KPIs)]
    C --> A[alertas-inventario]
    A --> K
    K --> L[lag-monitor]
    K --> UI[Kafka UI]
    G --> N[Jupyter KDD Dashboard]
```

## 5. Estructura del proyecto

```text
vestamarket-kafka-kraft-dockerized/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── README.md
├── Makefile
├── .env.example
├── src/vestamarket/
│   ├── config.py
│   ├── models.py
│   ├── utils.py
│   ├── producer_ventas.py
│   ├── consumer_inventario.py
│   ├── consumer_alertas_inventario.py
│   ├── lag_monitor.py
│   ├── kdd_pipeline.py
│   └── dashboard.py
├── scripts/
│   ├── create_topics.sh
│   ├── audit_lag.sh
│   ├── run_stress_test.sh
│   └── reset_project.sh
├── notebooks/
│   └── 01_kdd_vestamarket_dashboard.ipynb
├── docs/
│   ├── BUSINESS_CONTEXT.md
│   ├── ARCHITECTURE.md
│   ├── KAFKA_DESIGN.md
│   ├── DOCKER_EXECUTION_GUIDE.md
│   ├── KDD_METHODOLOGY.md
│   ├── TEST_PLAN.md
│   ├── GITHUB_GUIDE.md
│   └── PRODUCTION_EVOLUTION.md
├── diagrams/
│   └── architecture.mmd
├── data/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   └── sample/
└── tests/
    └── test_event_model.py
```

## 6. Ejecución 100% Docker

### 6.1 Levantar infraestructura completa

```bash
docker compose up -d --build
```

Esto levanta:

- Kafka KRaft
- Inicializador de topics
- Productor de ventas
- Consumidor de inventario
- Consumidor de alertas
- Monitor de lag
- Kafka UI
- JupyterLab

### 6.2 Verificar contenedores

```bash
docker compose ps
```

### 6.3 Ver logs del productor

```bash
docker compose logs -f producer-ventas
```

### 6.4 Ver logs del consumidor

```bash
docker compose logs -f consumer-inventario
```

### 6.5 Ver Consumer Lag

```bash
docker compose exec kafka-kraft kafka-consumer-groups \
  --bootstrap-server localhost:9092 \
  --describe \
  --group grupo-inventario-vestamarket
```

También se incluye:

```bash
bash scripts/audit_lag.sh
```

### 6.6 Acceder a Kafka UI

Abrir en navegador:

```text
http://localhost:8085
```

### 6.7 Acceder a JupyterLab

Abrir en navegador:

```text
http://localhost:8888
```

Token configurado:

```text
vestamarket
```

Notebook principal:

```text
notebooks/01_kdd_vestamarket_dashboard.ipynb
```

## 7. Simulación de Consumer Lag

Para generar lag artificial, detener el consumidor durante 30 segundos mientras el productor sigue enviando ventas:

```bash
docker compose stop consumer-inventario
sleep 30
docker compose exec kafka-kraft kafka-consumer-groups.sh \
  --bootstrap-server kafka-kraft:29092 \
  --describe \
  --group grupo-inventario-vestamarket
docker compose start consumer-inventario
```

O ejecutar:

```bash
bash scripts/run_stress_test.sh
```

## 8. Entregables clave para el profesor

| Requisito del caso | Implementación en este proyecto |
|---|---|
| Kafka KRaft sin ZooKeeper | `docker-compose.yml` con `KAFKA_PROCESS_ROLES=broker,controller` |
| Productor Python | `src/vestamarket/producer_ventas.py` |
| Topic `ventas-tpv` | Creado por `scripts/create_topics.sh` |
| JSON inmutable | Modelo `VentaTPVEvent` en `models.py` |
| Campos obligatorios | `id_ticket`, `id_tienda`, `importe_total`, `timestamp_creacion` |
| `acks=all` y `retries=5` | Configuración del productor |
| Key por tienda | `key=id_tienda` |
| Consumidor grupo inventario | `grupo-inventario-vestamarket` |
| Auto commit desactivado | `enable.auto.commit=False` |
| Commit manual | `consumer.commit(message=msg, asynchronous=False)` |
| Consumer Lag | `lag_monitor.py` y scripts de auditoría |
| KDD + Dashboard | Notebook en `/notebooks` |

## 9. Detener todo

```bash
docker compose down
```

Para eliminar volúmenes y reiniciar desde cero:

```bash
docker compose down -v
```

## 10. Nota técnica

Este repositorio está diseñado para que puedas abrirlo en PyCharm, editar código y documentación, pero la ejecución real de servicios y dependencias se realiza dentro de Docker. PyCharm aquí funciona como IDE, no como entorno de ejecución principal.

## Notebook KDD y Dashboard

El análisis exploratorio y el dashboard del proyecto se encuentran en:

[Ver notebook KDD de VestaMarket](notebooks/01_kdd_vestamarket_dashboard.ipynb)

Este notebook documenta las etapas del proceso KDD aplicadas al caso VestaMarket:
selección de datos, preprocesamiento, transformación, análisis, visualización e interpretación de resultados.