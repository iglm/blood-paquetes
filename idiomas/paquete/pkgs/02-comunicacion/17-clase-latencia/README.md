# Clase de latencia (`com17_clase_latencia`)

## Propósito

Clasifica una latencia en milisegundos en una de cuatro clases según umbrales fijos: clase 1 hasta 50 ms, clase 2 de 51 a 150 ms, clase 3 de 151 a 300 ms y clase 4 por encima de 300 ms. También dice si una latencia es aceptable frente a un umbral dado y cuánto margen queda hasta ese umbral. Una latencia fuera del dominio seguro devuelve clase 0, no es aceptable y tiene margen 0; ese margen 0 también es el resultado legítimo cuando la latencia alcanza o supera el umbral.

## Funciones

- `clase_latencia(ms: u64) -> u64`: Clase de 1 a 4 según los umbrales de 50, 150 y 300 ms; 0 fuera del dominio seguro.
- `es_latencia_aceptable(ms: u64, umbral_ms: u64) -> bool`: Verdadero si la latencia no supera el umbral; falso fuera del dominio seguro.
- `margen_latencia_ms(ms: u64, umbral_ms: u64) -> u64`: Milisegundos que faltan para llegar al umbral; 0 si ya se alcanzó o fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com17_clase_latencia.clase_latencia(51)  // 2
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Latencia de 0 a 10000 ms y umbral de 1 a 10000 ms. Fuera de ese dominio las funciones devuelven 0 o falso sin operar, así que no hay división por cero ni desbordamiento: no se divide ni se multiplica, y la única resta se hace solo cuando la latencia es menor que el umbral.
