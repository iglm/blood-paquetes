# salud_frecuencia_cardiaca — Frecuencia cardíaca y zonas

## Propósito
Frecuencia máxima estimada (220−edad y Tanaka 208−0,7·edad), zonas educativas 1–5 por porcentaje, método Karvonen y caída de recuperación. Estimaciones poblacionales. Código original de la casa. Referencia: Fórmulas publicadas 220−edad y Tanaka; zonas por porcentaje genéricas declaradas. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn hr_max_220(age_years: f64) -> f64 {`
- `pub fn hr_max_tanaka(age_years: f64) -> f64 {`
- `pub fn zone_low(hr_max: f64, zone: i64) -> f64 fails { Error } {`
- `pub fn zone_high(hr_max: f64, zone: i64) -> f64 fails { Error } {`
- `pub fn karvonen(resting_hr: f64, hr_max: f64, intensity_percent: f64) -> f64 {`
- `pub fn recovery_drop(peak_hr: f64, after_one_minute_hr: f64) -> f64 {`

## Ejemplo
```blood
assert salud_frecuencia_cardiaca.hr_max_220(40.0) == 180.0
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
