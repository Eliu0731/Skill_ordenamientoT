# Plantillas para priorización de arbolado urbano

Usa `arbolado-urbano-candidatos.csv` para registrar cada tramo/alternativa y
`arbolado-urbano-escenarios.csv` para probar pesos. El método completo está en
`../references/16-arbolado-urbano-y-zonas-urbanas.md`.

## Campos de candidatos

- `id`: identificador estable.
- `tramo`, `acera`, `longitud_m`, `fecha_dato`: unidad de diagnóstico y trazabilidad.
- `D_deficit_sombra`, `E_exposicion_termica`, `V_vulnerabilidad_uso`,
  `F_aptitud_residual`: valores normalizados 0–1 según la referencia 16.
- `costo_est`: coste estimado separado del índice.
- `estado_factibilidad`: APTO, CONDICIONAL o NO APTO.
- `fuente_D`…`fuente_F`: fuente, fecha y método de cada variable.
- `observaciones`: decisiones, ausencias y pendientes.

Las ausencias se escriben como desconocido; nunca como cero por defecto. Aplica primero
las restricciones no compensables y después el índice ponderado.
