# electronica_transformadores — Transformadores

## Propósito
Relación de vueltas, tensión secundaria, impedancia reflejada, eficiencia y pérdidas en cobre. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `transformer_turns_ratio(primary_turns, secondary_turns)` — Np/Ns relación de vueltas
- `transformer_secondary_v(primary_v, primary_turns, secondary_turns)` — Vp·Ns/Np V secundario
- `reflected_impedance_ohm(turns_ratio, load_ohms)` — relación²·Rcarga Ω reflejada
- `transformer_efficiency_percent(out_watts, loss_watts)` — 100·salida/(salida+pérdidas) %
- `copper_loss_w(amps, winding_ohms)` — I²·Rdevanado W pérdida en cobre

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_transformadores.transformer_turns_ratio(1000.0, 100.0)` = 10.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
