# datos_unidades — Unidades numéricas

## Propósito
Conversiones de longitud, masa, área y temperatura con factores exactos declarados (pulgada = 25,4 mm, libra = 0,45359237 kg, acre = 4046,8564224 m²). Código original; factores según definiciones internacionales SI e imperiales exactas.

## Funciones
- `convert_length(value, from, to) -> f64`
- `convert_mass(value, from, to) -> f64`
- `convert_area(value, from, to) -> f64`
- `celsius_to_fahrenheit(c) -> f64`
- `fahrenheit_to_celsius(f) -> f64`
- `celsius_to_kelvin(c) -> f64`

## Ejemplo
```blood
assert datos_unidades.convert_length(1.0, .Kilometer, .Meter) == 1000.0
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
Producido por Muse 8, carril datos y estadística de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
