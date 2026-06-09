# Metodología KDD aplicada

El notebook `01_kdd_vestamarket_dashboard.ipynb` organiza el análisis siguiendo KDD.

## Etapas

1. **Comprensión del negocio:** necesidad de reducir latencia, preservar auditoría y evitar stock ficticio.
2. **Selección de datos:** eventos de venta provenientes del topic `ventas-tpv` y KPIs de lag.
3. **Preprocesamiento:** conversión de tipos, fechas, importes y cantidades.
4. **Transformación:** agregación por tienda, producto, canal, partición y tiempo.
5. **Minería / análisis:** identificación de tiendas con mayor venta, artículos críticos y particiones con mayor carga.
6. **Interpretación:** lectura de KPIs para explicar impacto operativo.
7. **Dashboard:** visualizaciones para soportar decisiones de inventario.

## Interpretaciones esperadas

- Las ventas por tienda muestran la distribución de carga comercial.
- Las unidades por artículo ayudan a detectar presión de stock.
- El ticket medio permite comparar comportamiento entre canales.
- El lag por partición evidencia retrasos operativos en consumidores.
