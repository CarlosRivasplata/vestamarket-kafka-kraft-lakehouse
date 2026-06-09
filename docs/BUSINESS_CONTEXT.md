# Contexto de negocio: VestaMarket S.A.

VestaMarket S.A. representa una compañía retail con operación omnicanal: tiendas físicas, e-commerce, centros de distribución e integración IoT. El problema central es que la arquitectura anterior no podía absorber el volumen de eventos generado durante campañas de alta demanda.

## Problemas identificados

| Problema | Impacto técnico | Impacto de negocio |
|---|---|---|
| Polling REST síncrono | Acoplamiento entre sistemas | Lentitud operativa |
| SQL directo sobre BD transaccional | Bloqueos y degradación | Mala experiencia en app móvil |
| Updates destructivos | Sin historial completo | Auditoría incompleta |
| Desincronización de stock | Ventas con stock ficticio | Reclamaciones y pérdida de confianza |

## Necesidad empresarial

La empresa requiere una plataforma capaz de capturar eventos de venta en tiempo real, preservar la secuencia por tienda, permitir reprocesamiento y facilitar la medición del retraso operativo con Consumer Lag.
