# Generaciones entre años (`his04_generaciones_entre_anos`)

## Propósito

Estima cuántas generaciones caben entre dos años, dada una duración generacional en años (por ejemplo, 25 o 30). Ofrece el conteo de generaciones completas, una estimación redondeada a la generación más cercana y una comprobación de si el intervalo abarca al menos una cantidad dada. Una duración de 0, un intervalo vacío o invertido devuelven 0, y pedir abarcar 0 generaciones devuelve `false`, para evitar divisiones por cero y resultados sin sentido.

## Funciones

- `generaciones_completas(inicio: u64, fin: u64, duracion: u64) -> u64`: Generaciones enteras completas entre `inicio` y `fin`; 0 si `duracion` es 0 o `fin` no supera a `inicio`.
- `generaciones_estimadas(inicio: u64, fin: u64, duracion: u64) -> u64`: Generaciones estimadas con redondeo mitad arriba; mismas guardas que la función anterior.
- `abarca_generaciones(inicio: u64, fin: u64, cantidad: u64, duracion: u64) -> bool`: Devuelve `true` si las generaciones completas alcanzan `cantidad`; `false` si `cantidad` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his04_generaciones_entre_anos.generaciones_completas(1900, 2026, 25)  // 5
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera, resto y redondeo de la aritmética de enteros y de `statistics`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos habituales y duraciones generacionales de unas pocas décadas; multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
