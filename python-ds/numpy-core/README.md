# numpy_core — Núcleo NumPy en Blood

Subconjunto real y compilable de la API de NumPy sobre vectores `f64`, en Blood 0.0.26. Funciones: `arange`, `linspace`, `zeros`, `ones`, `sum`, `mean`, `var`, `std`, `min`, `max`, `argmin`, `argmax`, `cumsum`, `diff`, `dot`, `norm`, `clip`, `abs_vec`, `sqrt_vec`, `add`, `sub`, `mul`, `div`.

Qué NO es: no es NumPy completo. Sin BLAS, sin broadcasting general, sin arreglos multidimensionales ni dtypes. La varianza es poblacional, como `numpy.var` por defecto.

Ejemplo verificado en `lib_tests.blood`: `mean([1,2,3]) == 2`, `dot([1,2],[3,4]) == 11`, `norm([3,4]) == 5`.

Uso: `blood test` dentro de esta carpeta.

Licencia: NumPy es BSD-3-Clause; esta es una reimplementación propia de la API pública, sin código copiado. Código propio MIT. Autor: Lucas Mateo Tabares Franco.
