# Zona por latitud (`geo14_zona_latitud`)

## Propósito

Clasifica una latitud en su zona climática. Como `u64` no admite signo, la latitud se expresa en grados multiplicados por 100 sin signo (4500 significa 45,00°) y el hemisferio se indica aparte con un `bool` (`es_sur`). Las zonas usan umbrales redondeados declarados: tropical por debajo de 23,50°, templada de 23,50° a 66,49° y polar de 66,50° a 90,00°. Una latitud mayor que 90,00° es inválida: su código de zona es 3, su código combinado es 99 y la distancia al polo devuelve 0 en vez de restar por debajo de cero.

## Funciones

- `es_valida(latitud_x100: u64) -> bool`: Devuelve `true` cuando la latitud x100 no supera 9000 (90,00°).
- `zona_codigo(latitud_x100: u64) -> u64`: 0 tropical, 1 templada, 2 polar y 3 inválida, según los umbrales declarados.
- `distancia_polo_x100(latitud_x100: u64) -> u64`: Grados x100 que faltan hasta el polo; devuelve 0 si la latitud es inválida.
- `es_tropical(latitud_x100: u64) -> bool`: Devuelve `true` cuando la latitud está por debajo de 23,50°.
- `codigo_zona_hemisferio(latitud_x100: u64, es_sur: bool) -> u64`: Código combinado: zona por 2, más 1 si es hemisferio sur; 99 si la latitud es inválida.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo14_zona_latitud.zona_codigo(4500)  // 1
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de clasificación por intervalos y de ángulos de `math`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Latitudes x100 entre 0 y 9000 con el hemisferio en el `bool` aparte; valores mayores se tratan como inválidos sin resta bajo cero ni desbordamiento.
