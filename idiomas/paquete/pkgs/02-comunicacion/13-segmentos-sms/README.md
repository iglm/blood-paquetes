# Segmentos de un SMS (`com13_segmentos_sms`)

## Propósito

Cuenta cuántos segmentos de 160 caracteres ocupa un mensaje de texto, cuántos caracteres quedan libres en el último segmento y cuántos caracteres lleva ese último segmento. Un mensaje de 0 caracteres no ocupa ningún segmento y devuelve 0 en las tres funciones; si el mensaje llena justo el último segmento, los caracteres restantes son 0. Cualquier entrada fuera del dominio seguro devuelve 0.

## Funciones

- `segmentos_sms(caracteres: u64) -> u64`: Segmentos de 160 caracteres que ocupa el mensaje, redondeados hacia arriba; 0 si no hay caracteres o fuera del dominio seguro.
- `caracteres_restantes_ultimo(caracteres: u64) -> u64`: Caracteres libres en el último segmento; 0 si no hay caracteres, si el último segmento está lleno o fuera del dominio seguro.
- `caracteres_en_ultimo_segmento(caracteres: u64) -> u64`: Caracteres que lleva el último segmento, de 1 a 160; 0 si no hay caracteres o fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com13_segmentos_sms.segmentos_sms(161)  // 2
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 100000 caracteres. Fuera de ese dominio las funciones devuelven 0 sin operar, y el divisor y el módulo son siempre la constante 160, así que no hay división por cero ni desbordamiento: la suma intermedia mayor es 100000 más 159.
