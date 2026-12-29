# salud_vitaminas — Vitaminas, referencias genéricas

## Propósito
Porcentaje de una referencia diaria pasada como parámetro, resto hasta la referencia, porciones para alcanzarla y cociente frente a un límite superior también parámetro. No congela tablas por edad o sexo ni recomienda suplementos. Código original de la casa. Referencia: Método porcentaje de referencia genérico; valores de referencia y límites entran como parámetros que el usuario debe verificar en fuente oficial vigente. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn percent_of_reference(amount: f64, reference: f64) -> f64 fails { Error } {`
- `pub fn remaining_to_reference(amount: f64, reference: f64) -> f64 {`
- `pub fn servings_needed(target: f64, per_serving: f64) -> f64 fails { Error } {`
- `pub fn upper_limit_ratio(amount: f64, upper_limit: f64) -> f64 fails { Error } {`
- `pub fn weekly_average(values: [f64]) -> f64 fails { Error } {`
- `pub fn iu_to_mcg_vitamin_d(iu: f64) -> f64 {`

## Ejemplo
```blood
assert salud_vitaminas.percent_of_reference(45.0, 90.0)? == 50.0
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
