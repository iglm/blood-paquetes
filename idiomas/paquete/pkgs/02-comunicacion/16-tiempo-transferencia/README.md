# Tiempo de transferencia (`com16_tiempo_transferencia`)

## Propósito

Calcula cuánto tarda en transferirse una cantidad de megabytes (MB) a una velocidad en megabits por segundo (Mbps), cuántos MB caben en un tiempo dado y qué velocidad hace falta para un plazo. La conversión usa 8 megabits por megabyte. Los segundos y los MB completos truncan hacia abajo, y la velocidad necesaria redondea hacia arriba para que alcance para el plazo. Una velocidad en cero o cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando no hay nada que transferir o el tiempo no alcanza para un segundo o un MB completo.

## Funciones

- `segundos_transferencia(mb: u64, mbps: u64) -> u64`: Segundos completos que tarda la transferencia, truncados; 0 fuera del dominio seguro.
- `mb_en_tiempo(segundos: u64, mbps: u64) -> u64`: Megabytes completos que se transfieren en ese tiempo, truncados; 0 fuera del dominio seguro.
- `mbps_necesarios(mb: u64, segundos: u64) -> u64`: Velocidad en Mbps que haría falta para transferir esos MB en ese plazo, redondeada hacia arriba; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com16_tiempo_transferencia.segundos_transferencia(100, 80)  // 10
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 10000000 MB, velocidad de 1 a 100000 Mbps y tiempo de 0 a 86400 segundos (un día); en `mbps_necesarios` el plazo va de 1 a 86400 segundos. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 86400 por 100000 en `mb_en_tiempo`.
