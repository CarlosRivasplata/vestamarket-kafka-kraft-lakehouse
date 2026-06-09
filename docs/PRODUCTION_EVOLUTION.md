# Evolución recomendada para producción

Aunque este proyecto es local y académico, se documentan mejoras realistas para una empresa como VestaMarket.

## Mejoras sugeridas

| Mejora | Justificación |
|---|---|
| Schema Registry | Validar contratos de eventos y evitar roturas entre equipos |
| Formato Avro/Protobuf | Reducir tamaño y mejorar evolución de esquemas |
| Kafka Connect / Event Hubs Capture | Persistencia automática hacia Data Lake |
| DLQ | Separar eventos erróneos sin detener el flujo |
| Prometheus + Grafana | Monitoreo operacional real |
| Idempotencia en alertas | Reducir duplicidad en eventos derivados |
| Particionamiento revisado | Ajustar particiones según volumen real por tienda |
| CI/CD | Validar tests y despliegues antes de producción |

## Azure Event Hubs

El caso plantea una evolución hacia Azure Event Hubs Premium compatible con API Kafka y Event Hubs Capture para persistencia económica en Data Lake. Este repositorio mantiene Kafka local para desarrollo reproducible, pero su diseño de productor/consumidor es portable a un broker compatible con la API Kafka.
