# Tasa de respuesta (`com14_tasa_respuesta`)

## Propósito

Mide la tasa de respuesta de un envío: el porcentaje de respuestas sobre los mensajes enviados, cuántas respuestas hacen falta para alcanzar un porcentaje meta y cuántas faltan todavía para esa meta. El porcentaje trunca hacia abajo; las respuestas para la meta se redondean hacia arriba para alcanzarla de verdad, y las que faltan nunca bajan de 0. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando no hay respuestas, cuando la meta es 0 o cuando la meta ya se alcanzó.

## Funciones

- `porcentaje_respuesta(respuestas: u64, enviados: u64) -> u64`: Porcentaje de respuesta, truncado; 0 fuera del dominio seguro.
- `respuestas_para_meta(enviados: u64, porcentaje_meta: u64) -> u64`: Respuestas necesarias para alcanzar ese porcentaje meta, redondeadas hacia arriba; 0 fuera del dominio seguro o si la meta es 0.
- `respuestas_faltantes_para_meta(respuestas: u64, enviados: u64, porcentaje_meta: u64) -> u64`: Respuestas que faltan para la meta, sin bajar de 0; 0 fuera del dominio seguro o si la meta ya se alcanzó.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com14_tasa_respuesta.porcentaje_respuesta(25, 200)  // 12
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 1 a 10000000 mensajes enviados, respuestas de 0 hasta el número de enviados y porcentaje meta de 0 a 100. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 10000000 por 100. La resta de las respuestas faltantes solo se hace cuando las necesarias superan a las actuales, así que tampoco hay resta bajo cero.
