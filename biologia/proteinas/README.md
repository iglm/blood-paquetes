# biologia_proteinas — Proteínas

## Propósito
Proteínas y enzimas: Beer-Lambert, masa peptídica, Henderson-Hasselbalch, Michaelis-Menten y actividad específica. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `protein_conc_a280(absorbance, extinction, path_cm)` — A/(ε·l) (Beer-Lambert)
- `peptide_mass_da(sum_aa_mass, residue_count)` — Σ aminoácidos − (n−1)·18,015 (agua perdida)
- `fraction_deprotonated(pka, ph)` — 1/(1+10^(pKa−pH)) (Henderson-Hasselbalch)
- `enzyme_rate_mm(vmax, substrate, km)` — Vmax·S/(Km+S) (Michaelis-Menten)
- `specific_activity(units, protein_mg)` — unidades/mg de proteína

## Ejemplo
`biologia_proteinas.protein_conc_a280(0.85, 1.0, 1.0)` = 0.85, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
