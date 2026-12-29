# Duración de un conflicto (`his09_duracion_conflicto`)

## Propósito

Mide la duración de un conflicto o periodo histórico entre su año de inicio y su año de fin: en años transcurridos, en años contados de forma inclusiva (contando ambos extremos), en meses aproximados y con su año medio. También permite comprobar si el conflicto fue largo según un umbral. Si el año de fin es anterior al de inicio, las duraciones devuelven 0, el año medio devuelve 0 y la comprobación de umbral devuelve `false`.

## Funciones

- `duracion_anos(ano_inicio: u64, ano_fin: u64) -> u64`: Años transcurridos entre el inicio y el fin; devuelve 0 si el fin es anterior al inicio.
- `duracion_inclusiva(ano_inicio: u64, ano_fin: u64) -> u64`: Años calendario tocados por el conflicto, contando el inicial y el final; devuelve 0 si el fin es anterior al inicio.
- `duracion_en_meses(ano_inicio: u64, ano_fin: u64) -> u64`: Duración aproximada en meses, como la duración en años multiplicada por 12.
- `es_conflicto_largo(ano_inicio: u64, ano_fin: u64, umbral_anos: u64) -> bool`: Devuelve `true` cuando la duración alcanza o supera `umbral_anos`; devuelve `false` si el fin es anterior al inicio.
- `ano_medio_conflicto(ano_inicio: u64, ano_fin: u64) -> u64`: Año central del conflicto, con división entera; devuelve 0 si el fin es anterior al inicio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his09_duracion_conflicto.duracion_anos(1939, 1945)  // 6
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de diferencia entre fechas de `datetime` y de manejo de años de `calendar`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años de inicio y fin históricos normales (del año 1 a unos pocos miles) y umbrales acotados a ese orden; las restas están guardadas para no restar nunca un mayor de un menor y la multiplicación por 12 queda lejos del límite de `u64`.
