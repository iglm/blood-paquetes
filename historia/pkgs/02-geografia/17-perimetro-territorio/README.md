# Perímetro de territorio (`geo17_perimetro_territorio`)

## Propósito

Calcula el perímetro de un territorio aproximado como rectángulo, triángulo o polígono regular, con lados en kilómetros. Un polígono con menos de 3 lados no es un polígono, así que en ese caso el perímetro devuelto es 0. También permite comprobar si un perímetro alcanza un mínimo dado, por ejemplo para estimar cercas o rondas de vigilancia.

## Funciones

- `perimetro_rectangular(largo_km: u64, ancho_km: u64) -> u64`: Perímetro en km de un rectángulo.
- `perimetro_triangular(lado_a_km: u64, lado_b_km: u64, lado_c_km: u64) -> u64`: Perímetro en km de un triángulo de lados dados.
- `perimetro_poligono_regular(lados: u64, longitud_lado_km: u64) -> u64`: Perímetro en km de un polígono regular; devuelve 0 si `lados` es menor que 3.
- `es_perimetro_suficiente(perimetro_km: u64, minimo_km: u64) -> bool`: Devuelve `true` cuando el perímetro alcanza o supera `minimo_km`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo17_perimetro_territorio.perimetro_rectangular(12, 8)  // 40
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de suma y multiplicación enteras exactas para medidas geométricas elementales. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Lados de territorios reales en kilómetros enteros (de 0 a unos pocos miles de km) y polígonos de hasta unos pocos cientos de lados; las sumas y multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
