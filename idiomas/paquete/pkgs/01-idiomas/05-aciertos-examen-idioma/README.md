# Aciertos en un examen de idioma (`idi05_aciertos_examen_idioma`)

## Propósito

Convierte los aciertos de un examen de idioma en porcentaje, calcula cuántos aciertos hacen falta para aprobar con un umbral dado y dice si un resultado aprueba. El porcentaje trunca hacia abajo; los aciertos necesarios redondean hacia arriba, porque con un acierto menos se quedaría por debajo del umbral. La comprobación de aprobación compara sin truncar, así que 2 aciertos de 3 no aprueban un umbral del 67 por ciento. Un total en cero, más aciertos que el total, un umbral fuera de 1 a 100 o cualquier entrada fuera del dominio seguro devuelve 0, y `false` en la comprobación de aprobación; ese 0 también es el resultado legítimo cuando no hay ningún acierto.

## Funciones

- `porcentaje_aciertos(aciertos: u64, total: u64) -> u64`: Porcentaje de aciertos, truncado; 0 fuera del dominio seguro.
- `aciertos_para_aprobar(total: u64, umbral_porcentaje: u64) -> u64`: Aciertos necesarios para alcanzar el umbral, redondeado hacia arriba; 0 fuera del dominio seguro.
- `aprueba(aciertos: u64, total: u64, umbral_porcentaje: u64) -> bool`: Si el resultado alcanza el umbral, comparado sin truncar; `false` fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi05_aciertos_examen_idioma.porcentaje_aciertos(45, 50)  // 90
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Total de 1 a 10000 preguntas, aciertos de 0 hasta el total y umbral de 1 a 100 por ciento. Fuera de ese dominio las funciones devuelven 0 o `false` sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 10000 por 100.
