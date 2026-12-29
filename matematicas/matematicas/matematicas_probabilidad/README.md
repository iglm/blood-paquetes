# matematicas_probabilidad — Probabilidad

## Propósito
Probabilidad simple, complemento, unión, independencia, condicional, teorema de Bayes, valor esperado y odds, con denominadores validados. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `simple(favorable: u64, total: u64) -> f64 fails { Error } {`
- `complement(p: f64) -> f64 {`
- `union(p_a: f64, p_b: f64, p_both: f64) -> f64 {`
- `independent_both(p_a: f64, p_b: f64) -> f64 {`
- `conditional(p_both: f64, p_given: f64) -> f64 fails { Error } {`
- `bayes(prior: f64, likelihood: f64, evidence: f64) -> f64 fails { Error } {`
- `expected_value(values: [f64], probabilities: [f64]) -> f64 fails { Error } {`
- `odds(p: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_probabilidad.complement(0.25) == 0.75
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril matemáticas y estadística avanzada (ola 3) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
