# Plan de pruebas

## Prueba 1: creación de topics

```bash
docker compose exec kafka-kraft kafka-topics.sh --bootstrap-server kafka-kraft:29092 --list
```

Resultado esperado:

- `ventas-tpv`
- `logistica-tracking`
- `alertas-inventario`

## Prueba 2: productor

```bash
docker compose logs -f producer-ventas
```

Debe verse la partición y offset asignado.

## Prueba 3: consumidor con commit manual

```bash
docker compose logs -f consumer-inventario
```

Debe verse `commit=manual_ok` después de procesar eventos.

## Prueba 4: Consumer Lag

```bash
bash scripts/run_stress_test.sh
```

Resultado esperado: lag positivo durante la parada del consumidor y reducción progresiva al reactivarlo.

## Prueba 5: notebook KDD

Abrir `http://localhost:8888`, ejecutar el notebook y comprobar gráficos.
