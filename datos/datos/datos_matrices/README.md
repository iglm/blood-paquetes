# datos_matrices — Matrices pequeñas

## Propósito
Matrices densas pequeñas como filas de números: forma, suma, escala, transpuesta, multiplicación, identidad y determinante 2×2, con errores de forma declarados. Código original; referencia de método: operaciones de NumPy (licencia BSD-3-Clause), sin copiar código. Blood ya trae el paquete oficial `math` para vectores y matrices 2D/3D; este es el mínimo tabular del carril.

## Funciones
- `add(a, b) -> Vec<Vec<f64>> fails { Error }`
- `multiply(a, b) -> Vec<Vec<f64>> fails { Error }`
- `transpose(a) -> Vec<Vec<f64>> fails { Error }`
- `identity(n) -> Vec<Vec<f64>>`
- `determinant_2x2(a) -> f64 fails { Error }`
- `shape(matrix) -> Shape fails { Error }`
- `scale(matrix, factor) -> Vec<Vec<f64>> fails { Error }`

## Ejemplo
```blood
let m = datos_matrices.multiply([[1.0, 2.0]], [[3.0], [4.0]])?
assert m[0][0] == 11.0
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
