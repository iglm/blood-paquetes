# biologia_celula — Cell

## Purpose
Cell geometry and transport: surface/volume, diffusion and van't Hoff osmotic pressure. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `sphere_surface_volume(radius_um)` — 3/r (sphere)
- `sphere_volume_um3(radius_um)` — (4/3)π r³
- `diffusion_time_s(distance_um, diffusion_um2_s)` — x²/(2D)
- `osmotic_pressure_kpa(vant_hoff, molarity, temp_k)` — i·C·R·T (van't Hoff, R=8.314)
- `cube_surface_volume(side_um)` — 6/side (cube)

## Example
`biologia_celula.sphere_surface_volume(5.0)` = 0.6, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
