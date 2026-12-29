# Palabras de un guion (`com12_palabras_guion`)

## Propósito

Convierte entre minutos de locución y palabras de guion según el ritmo en palabras por minuto (ppm). Las palabras que caben en unos minutos son el producto exacto; los minutos para un guion se redondean hacia arriba para que el tiempo alcance para todas las palabras, y los segundos para un guion también se redondean hacia arriba. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando los minutos o las palabras son 0.

## Funciones

- `palabras_en_minutos(minutos: u64, palabras_por_minuto: u64) -> u64`: Palabras que se dicen en esos minutos a ese ritmo; 0 fuera del dominio seguro.
- `minutos_para_palabras(palabras: u64, palabras_por_minuto: u64) -> u64`: Minutos necesarios para decir esas palabras, redondeados hacia arriba; 0 fuera del dominio seguro o si las palabras son 0.
- `segundos_para_palabras(palabras: u64, palabras_por_minuto: u64) -> u64`: Segundos necesarios para decir esas palabras, redondeados hacia arriba; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com12_palabras_guion.palabras_en_minutos(10, 150)  // 1500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Minutos de 0 a 1440 (un día), ritmo de 1 a 400 palabras por minuto y hasta 500000 palabras en las conversiones inversas. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 500000 por 60 en los segundos para un guion.
