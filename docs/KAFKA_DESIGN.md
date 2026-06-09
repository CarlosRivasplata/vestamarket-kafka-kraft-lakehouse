# Diseño Kafka

## Topics

| Topic | Key | Particiones | Garantía |
|---|---|---:|---|
| `ventas-tpv` | `id_tienda` | 6 | At-least-once con `acks=all` |
| `logistica-tracking` | `id_pedido` | 4 | At-most-once según caso |
| `alertas-inventario` | `id_articulo` | 2 | Diseño preparado para idempotencia |

## Productor de ventas

Configuración relevante:

```python
"acks": "all"
"retries": 5
```

Esto prioriza no perder transacciones económicas. La key `id_tienda` permite que todas las ventas de una misma tienda se ordenen dentro de la misma partición.

## Consumidor de inventario

Configuración relevante:

```python
"enable.auto.commit": False
```

El commit se realiza únicamente después de procesar el mensaje:

```python
consumer.commit(message=msg, asynchronous=False)
```

Esto implementa una semántica **At-Least-Once**: si el proceso cae antes del commit, el mensaje puede reprocesarse, pero no se pierde.

## Consumer Lag

El lag se calcula como:

```text
Lag = LOG-END-OFFSET - CURRENT-OFFSET
```

Un lag alto implica que la app móvil o los sistemas de inventario podrían mostrar stock desactualizado.
