# electronica_energia — Energía eléctrica

## Propósito
Consumo en kWh, costo, emisiones, eficiencia y retorno. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `energy_kwh(watts, hours)` — W·h/1000 kWh
- `energy_cost(watts, hours, price_per_kwh)` — kWh·precio
- `energy_co2_kg(watts, hours, kg_per_kwh)` — kWh·kgCO2/kWh
- `conversion_efficiency_percent(out_watts, in_watts)` — 100·salida/entrada %
- `payback_years(investment, monthly_saving)` — inversión/(ahorro mensual·12) años

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_energia.energy_kwh(100.0, 10.0)` = 1.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
