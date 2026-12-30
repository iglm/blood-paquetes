# electronica_seguridad_electrica — Seguridad eléctrica

## Propósito
Corriente corporal, tensión de contacto, falla a tierra y umbral diferencial. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `body_current_ma(volts, body_ohms)` — 1000·V/Rcuerpo mA
- `touch_voltage_v(fault_amps, earth_ohms)` — Ifalla·Rtierra V contacto
- `earth_fault_amps(volts, source_ohms, earth_ohms)` — V/(Rfuente+Rtierra) A falla
- `let_through_i2t(fault_amps, seconds)` — I²·t A²s energía dejada pasar
- `rcd_threshold_percent(leakage_ma)` — 100·fuga/30 mA % del umbral diferencial

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_seguridad_electrica.body_current_ma(120.0, 1000.0)` = 120.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
