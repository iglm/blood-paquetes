# biologia_celula — Célula

## Propósito
Geometría y transporte celular: superficie/volumen, difusión y presión osmótica de van't Hoff. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `sphere_surface_volume(radius_um)` — 3/r (esfera)
- `sphere_volume_um3(radius_um)` — (4/3)π r³
- `diffusion_time_s(distance_um, diffusion_um2_s)` — x²/(2D)
- `osmotic_pressure_kpa(vant_hoff, molarity, temp_k)` — i·C·R·T (van't Hoff, R=8,314)
- `cube_surface_volume(side_um)` — 6/lado (cubo)

## Ejemplo
`biologia_celula.sphere_surface_volume(5.0)` = 0.6, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
