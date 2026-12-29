# Antigüedad desde un año (`his06_antiguedad_desde_ano`)

## Propósito

Calcula cuántos años han pasado desde el año de un evento histórico hasta un año de referencia, su equivalente en décadas completas y si esa antigüedad alcanza un umbral dado. También permite recuperar el año de un evento a partir de su antigüedad. Si el evento está en el futuro respecto al año de referencia, la antigüedad devuelta es 0 y la comprobación de umbral devuelve `false`, para no restar un número mayor de uno menor con `u64`.

## Funciones

- `antiguedad(ano_evento: u64, ano_actual: u64) -> u64`: Años transcurridos entre ambos años; devuelve 0 si el evento es posterior al año actual.
- `antiguedad_en_decadas(ano_evento: u64, ano_actual: u64) -> u64`: Décadas completas contenidas en la antigüedad.
- `es_antiguo(ano_evento: u64, ano_actual: u64, umbral_anos: u64) -> bool`: Devuelve `true` cuando la antigüedad alcanza o supera `umbral_anos`; devuelve `false` si el evento aún no ha ocurrido.
- `ano_desde_antiguedad(antiguedad_anos: u64, ano_actual: u64) -> u64`: Año del evento que tendría esa antigüedad en el año actual; devuelve 0 si la antigüedad supera al año actual.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his06_antiguedad_desde_ano.antiguedad(1810, 2026)  // 216
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de diferencia entre fechas de `datetime` y de manejo de años de `calendar`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos y de referencia normales (del año 1 a unos pocos miles) y umbrales de antigüedad acotados a ese mismo orden; las restas están guardadas para no restar nunca un mayor de un menor.
