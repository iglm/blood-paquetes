# datos_histogramas — Histogramas

## Propósito
Histograma de intervalos iguales entre mínimo y máximo, con el máximo dentro del último intervalo, bordes y frecuencias relativas. Código original; referencia de método: `numpy.histogram` (licencia BSD-3-Clause de NumPy), sin copiar código.

## Funciones
- `histogram(xs, bins) -> Histogram fails { Error }`
- `relative_frequencies(histogram) -> Vec<f64>`

## Ejemplo
```blood
let h = datos_histogramas.histogram([0.0, 1.0, 2.0, 3.0], 2)?
assert h.counts == [2, 2]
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
