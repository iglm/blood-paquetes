# electronica_baterias — Baterías

## Propósito
Energía, autonomía, tasa C, serie y tiempo de carga de baterías. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `battery_energy_wh(volts, amp_hours)` — V·Ah Wh
- `battery_runtime_h(volts, amp_hours, load_watts)` — V·Ah/W h
- `battery_c_rate_amps(c_rate, amp_hours)` — tasa C·Ah A
- `battery_series_voltage(cells, cell_volts)` — celdas·Vcelda
- `battery_charge_time_h(amp_hours, charge_amps, efficiency)` — Ah/(A·eficiencia) h

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_baterias.battery_energy_wh(12.0, 100.0)` = 1200.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
