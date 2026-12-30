# electronica_resistencias_serie_paralelo — Resistencias serie-paralelo

## Propósito
Equivalente mixto, corriente, divisor y potencia en rama. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `mixed_equivalent_ohm(r_series, r_par1, r_par2)` — Rs + Rp1·Rp2/(Rp1+Rp2) Ω
- `mixed_total_amps(volts, r_series, r_par1, r_par2)` — V/Req A total
- `divider_output_v(volts, r_top, r_bottom)` — V·Rinf/(Rsup+Rinf) divisor
- `parallel_branch_power_w(volts, r_par1, r_par2)` — V²·(1/Rp1+1/Rp2) W en el paralelo
- `parallel_three_ohm(r1, r2, r3)` — 1/(1/R1+1/R2+1/R3) Ω

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_resistencias_serie_paralelo.mixed_equivalent_ohm(100.0, 200.0, 200.0)` = 200.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
