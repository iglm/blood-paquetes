# salud_minerales — Minerales, referencias genéricas

## Propósito
Porcentaje de referencia mineral como parámetro, sodio↔sal con factor aproximado 2,5 declarado, porciones y promedio semanal. No congela tablas ni recomienda suplementos. Código original de la casa. Referencia: Método genérico con parámetros; factor sodio-sal 2,5 declarado aproximación educativa. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn mineral_percent_of_reference(amount: f64, reference: f64) -> f64 fails { Error } {`
- `pub fn sodium_to_salt_g(sodium_g: f64) -> f64 {`
- `pub fn salt_to_sodium_g(salt_g: f64) -> f64 {`
- `pub fn mineral_servings_needed(target: f64, per_serving: f64) -> f64 fails { Error } {`
- `pub fn mineral_weekly_average(values: [f64]) -> f64 fails { Error } {`
- `pub fn mg_to_g(mg: f64) -> f64 {`

## Ejemplo
```blood
assert salud_minerales.sodium_to_salt_g(2.0) == 5.0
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
Producido por Muse 8, carril salud y cuerpo (ola 4) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
