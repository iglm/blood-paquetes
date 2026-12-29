# salud_imc — Índice de masa corporal

## Propósito
IMC de adultos (kg/m²), código de categoría de referencia OMS (0 bajo peso <18,5; 1 normal 18,5–<25; 2 sobrepeso 25–<30; 3 obesidad ≥30), rango de peso de referencia y distancia a ese rango. Código original de la casa. Referencia: Clasificación OMS del IMC en adultos, verificada 2026-12-29 en https://www.who.int/data/nutrition/nlis/info/malnutrition-in-women Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn bmi(weight_kg: f64, height_m: f64) -> f64 fails { Error } {`
- `pub fn category_code(value: f64) -> i64 {`
- `pub fn reference_weight_low(height_m: f64) -> f64 {`
- `pub fn reference_weight_high(height_m: f64) -> f64 {`
- `pub fn distance_to_reference(weight_kg: f64, height_m: f64) -> f64 {`
- `pub fn bmi_prime(value: f64) -> f64 {`

## Ejemplo
```blood
assert salud_imc.category_code(salud_imc.bmi(70.0, 1.75)?) == 1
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
