# electronica_inductores — Inductores

## Propósito
Reactancia, energía, paralelo, constante L/R y factor Q. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `inductor_reactance_ohm(freq_hz, henries)` — 2πfL Ω
- `inductor_energy_j(henries, amps)` — ½·L·I² J
- `inductor_parallel_h(l1, l2)` — L1·L2/(L1+L2) H
- `lr_time_constant_s(henries, ohms)` — L/R s
- `inductor_q(freq_hz, henries, ohms)` — 2πfL/R factor Q

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_inductores.inductor_reactance_ohm(60.0, 0.1)` = 37.69911184307752, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
