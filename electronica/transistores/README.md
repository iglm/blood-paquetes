# electronica_transistores — Transistores

## Propósito
Corriente de colector, transconductancia, disipación, resistencia de base y ganancia en dB. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `collector_amps(beta, base_amps)` — β·Ib A colector
- `transconductance_s(collector_amps, thermal_volts)` — Ic/Vt S transconductancia
- `transistor_power_w(vce, collector_amps)` — Vce·Ic W disipación
- `base_resistor_ohm(supply_v, vbe, base_amps)` — (Vs−Vbe)/Ib Ω base
- `voltage_gain_db(gain)` — 20·log10(ganancia) dB

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_transistores.collector_amps(100.0, 0.001)` = 0.1, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
