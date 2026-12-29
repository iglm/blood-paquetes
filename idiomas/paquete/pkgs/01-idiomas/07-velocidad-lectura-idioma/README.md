# Velocidad de lectura en un idioma (`idi07_velocidad_lectura_idioma`)

## Propósito

Mide la velocidad de lectura en palabras por minuto (ppm) a partir de las palabras leídas y los minutos empleados, y hace las conversiones inversas: minutos que toma un texto a una velocidad dada y palabras que se leen en unos minutos. La velocidad trunca hacia abajo; los minutos para un texto redondean hacia arriba, porque un minuto empezado cuenta entero. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo con cero palabras.

## Funciones

- `palabras_por_minuto(palabras: u64, minutos: u64) -> u64`: Velocidad en ppm, `palabras / minutos` truncada; 0 fuera del dominio seguro.
- `minutos_para_texto(palabras: u64, ppm: u64) -> u64`: Minutos para leer el texto, redondeados hacia arriba; 0 fuera del dominio seguro.
- `palabras_en_minutos(ppm: u64, minutos: u64) -> u64`: Palabras leídas en ese tiempo, `ppm * minutos`; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi07_velocidad_lectura_idioma.palabras_por_minuto(600, 3)  // 200
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 1000000 palabras, de 1 a 10000 minutos y velocidad de 1 a 2000 ppm en las conversiones inversas. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 2000 por 10000 y la suma mayor es 1000000 más 1999.
