# biologia_clasificacion_animales — Clasificación de animales

## Propósito
Diversidad y alometría animal: endemismo, especies por género, metabolismo de Kleiber y frecuencia cardiaca. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `endemic_percent(endemic, total)` — 100·endémicas/total
- `species_per_genus(species, genera)` — especies/géneros
- `kleiber_bmr_w(mass_kg)` — 3,4·masa^0,75 (Kleiber)
- `heart_rate_bpm(mass_kg)` — 241·masa^−0,25
- `brain_body_percent(brain_g, body_g)` — 100·cerebro/cuerpo

## Ejemplo
`biologia_clasificacion_animales.endemic_percent(35.0, 200.0)` = 17.5, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
