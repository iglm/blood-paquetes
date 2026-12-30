# biologia_anatomia_plantas — Plant anatomy

## Purpose
Leaf and vascular traits: specific leaf area, stomatal density, vessel conductivity and stem area. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `specific_leaf_area(area_cm2, dry_mass_g)` — area/dry mass (SLA)
- `leaf_mass_per_area(dry_mass_g, area_m2)` — dry mass/area (LMA)
- `stomatal_density(count, area_mm2)` — stomata/area
- `vessel_conductivity(radius_um, length_mm)` — r⁴/length (Hagen-Poiseuille, proportional)
- `stem_cross_area_cm2(diameter_cm)` — π·(d/2)²

## Example
`biologia_anatomia_plantas.specific_leaf_area(120.0, 0.6)` = 200, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
