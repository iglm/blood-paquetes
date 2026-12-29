# matematicas_pitagoras — Pitágoras y distancias

## Propósito
Hipotenusa, cateto despejado, comprobación de triángulo rectángulo y de terna pitagórica entera, y distancias euclidianas en dos y tres dimensiones. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `hypotenuse(a: f64, b: f64) -> f64 {`
- `leg(hypotenuse_value: f64, other_leg: f64) -> f64 fails { Error } {`
- `is_right(a: f64, b: f64, c: f64, tolerance: f64) -> bool {`
- `is_triple(a: u64, b: u64, c: u64) -> bool {`
- `distance_2d(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 {`
- `distance_3d(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_pitagoras.hypotenuse(3.0, 4.0) == 5.0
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
