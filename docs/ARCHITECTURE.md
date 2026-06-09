# Arquitectura técnica

## Decisión principal

Se adopta una arquitectura orientada a eventos usando Apache Kafka en modo KRaft. El proyecto elimina ZooKeeper y centraliza la coordinación del clúster en el controlador Raft interno.

## Componentes Docker

| Servicio | Función |
|---|---|
| `kafka-kraft` | Broker Kafka y controller KRaft |
| `topic-init` | Crea topics con particiones requeridas |
| `producer-ventas` | Simula terminales TPV y e-commerce |
| `consumer-inventario` | Procesa ventas, consolida KPIs y actualiza stock |
| `consumer-alertas-inventario` | Consume alertas derivadas |
| `lag-monitor` | Registra Consumer Lag por partición |
| `jupyter-kdd` | Ejecuta notebook KDD y dashboard |
| `kafka-ui` | Visualiza topics, particiones y grupos |

## Flujo de datos

1. El productor genera ventas inmutables en JSON.
2. Cada evento se envía a `ventas-tpv` usando `id_tienda` como key.
3. Kafka asigna la partición de acuerdo con la key.
4. El consumidor de inventario lee eventos con commit manual.
5. Los eventos crudos se guardan en Bronze.
6. Los datos tabulares limpios se guardan en Silver.
7. Los KPIs agregados se guardan en Gold.
8. Si el stock estimado baja del umbral, se publica una alerta en `alertas-inventario`.
9. El notebook KDD consume las capas analíticas y genera dashboard.

## Diagrama

Ver `diagrams/architecture.mmd`.
