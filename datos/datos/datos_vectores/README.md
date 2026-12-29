# datos_vectores — Vectores numéricos

## Propósito
Vectores numéricos de longitud cualquiera: suma, resta, escala, producto punto, norma, normalización, distancia y similitud coseno. Código original; referencia de método: operaciones de NumPy (licencia BSD-3-Clause), sin copiar código. Blood ya trae el paquete oficial `math` para vectores y matrices 2D/3D; este es el mínimo tabular de longitud cualquiera del carril.

## Funciones
- `add(a, b) -> Vec<f64> fails { Error }`
- `dot(a, b) -> f64 fails { Error }`
- `norm(a) -> f64`
- `normalize(a) -> Vec<f64> fails { Error }`
- `cosine_similarity(a, b) -> f64 fails { Error }`
- `subtract(a, b) -> Vec<f64> fails { Error }`
- `scale(a, factor) -> Vec<f64>`
- `distance(a, b) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_vectores.dot([1.0, 2.0], [3.0, 4.0])? == 11.0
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
