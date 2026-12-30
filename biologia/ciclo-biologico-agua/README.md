# biologia_ciclo_biologico_agua — Ciclo biológico del agua

## Propósito
Balance hídrico: coeficiente de escorrentía, tiempo de residencia, presión de vapor de Tetens y déficit. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `runoff_coefficient(runoff_mm, precip_mm)` — escorrentía/precipitación
- `residence_time_days(volume_m3, flow_m3_day)` — volumen/caudal
- `saturation_vapor_pressure_kpa(temp_c)` — 0,6108·exp(17,27T/(T+237,3)) (Tetens)
- `vapor_pressure_deficit_kpa(temp_c, rh_pct)` — PVS·(1−HR/100)
- `water_use_efficiency(biomass_kg, water_m3)` — biomasa/agua

## Ejemplo
`biologia_ciclo_biologico_agua.runoff_coefficient(180.0, 1200.0)` = 0.15, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
