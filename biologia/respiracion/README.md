# biologia_respiracion — Respiración

## Propósito
Fisiología respiratoria: cociente respiratorio, Fick, ventilación alveolar y espacio muerto de Bohr. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `respiratory_quotient(co2_ml_min, o2_ml_min)` — VCO₂/VO₂
- `fick_vo2_ml_min(cardiac_output_l_min, arterial_o2, venous_o2)` — gasto·10·(CaO₂−CvO₂) (Fick)
- `alveolar_ventilation(tidal_ml, dead_space_ml, rate_min)` — (volumen corriente − espacio muerto)·frecuencia
- `minute_ventilation(tidal_ml, rate_min)` — volumen corriente·frecuencia
- `bohr_dead_space_fraction(paco2, peco2)` — (PaCO₂−PeCO₂)/PaCO₂ (Bohr)

## Ejemplo
`biologia_respiracion.respiratory_quotient(200.0, 250.0)` = 0.8, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
