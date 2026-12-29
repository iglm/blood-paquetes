# Mensajes por hora (`com20_mensajes_por_hora`)

## Propósito

Calcula el ritmo de mensajes por hora a partir de cuántos mensajes se enviaron en cuántos minutos, cuántos minutos hacen falta para enviar una cantidad de mensajes a un ritmo dado y cuántos mensajes caben en unos minutos a ese ritmo. El ritmo y los mensajes que caben truncan hacia abajo, y los minutos necesarios redondean hacia arriba para que el tiempo alcance. Un tiempo o un ritmo en cero, o cualquier entrada fuera del dominio seguro, devuelve 0; ese 0 también es el resultado legítimo cuando no hay mensajes o el tiempo no alcanza para un mensaje completo.

## Funciones

- `mensajes_por_hora(mensajes: u64, minutos: u64) -> u64`: Ritmo de mensajes por hora, truncado; 0 fuera del dominio seguro.
- `minutos_para_mensajes(mensajes: u64, tasa_por_hora: u64) -> u64`: Minutos que hacen falta para esos mensajes a ese ritmo, redondeados hacia arriba; 0 fuera del dominio seguro.
- `mensajes_en_minutos(minutos: u64, tasa_por_hora: u64) -> u64`: Mensajes completos que caben en esos minutos a ese ritmo, truncados; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com20_mensajes_por_hora.mensajes_por_hora(120, 60)  // 120
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 1000000 mensajes, de 1 a 10080 minutos (una semana) en el ritmo y de 0 a 10080 minutos en los mensajes que caben, y ritmo de 1 a 1000000 mensajes por hora. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 10080 por 1000000 en los mensajes que caben.
