# Duración de llamada y costo (`com19_duracion_llamada_costo`)

## Propósito

Calcula el costo en centavos de una llamada según su duración en minutos y la tarifa en centavos por minuto, cuántos minutos completos se pueden pagar con un presupuesto en centavos y cuánto cuesta una hora a esa tarifa. La división de los minutos con presupuesto trunca hacia abajo: un minuto que no se puede pagar entero no cuenta. Una tarifa en cero o cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando la llamada dura cero minutos o el presupuesto no alcanza para un minuto.

## Funciones

- `costo_llamada_centavos(minutos: u64, tarifa_centavos_por_minuto: u64) -> u64`: Costo total de la llamada en centavos; 0 fuera del dominio seguro.
- `minutos_con_presupuesto(presupuesto_centavos: u64, tarifa_centavos_por_minuto: u64) -> u64`: Minutos completos que se pueden pagar con el presupuesto, truncados; 0 fuera del dominio seguro.
- `costo_por_hora_centavos(tarifa_centavos_por_minuto: u64) -> u64`: Costo de una hora de llamada en centavos; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com19_duracion_llamada_costo.costo_llamada_centavos(30, 15)  // 450
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 10080 minutos (una semana), tarifa de 1 a 10000 centavos por minuto y presupuesto de 0 a 10000000 centavos. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 10080 por 10000 en el costo de la llamada.
