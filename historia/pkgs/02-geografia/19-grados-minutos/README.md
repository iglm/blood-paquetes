# Grados y minutos (`geo19_grados_minutos`)

## Propósito

Convierte entre grados y minutos de arco para coordenadas geográficas, donde un grado equivale a 60 minutos. Permite pasar una coordenada en grados y minutos a minutos totales y descomponer minutos totales en grados y minutos restantes. Una coordenada con 60 o más minutos no es válida en esta notación, así que la conversión a minutos totales devuelve 0 en ese caso, y la comprobación de validez acepta como máximo 90 grados para latitud o 180 para longitud según el tope que se pase, con minutos en 0 justo en el tope.

## Funciones

- `grados_a_minutos(grados: u64) -> u64`: Minutos de arco equivalentes a los grados dados.
- `grados_minutos_a_minutos_totales(grados: u64, minutos: u64) -> u64`: Minutos totales de una coordenada; devuelve 0 si `minutos` es 60 o más.
- `minutos_totales_a_grados(minutos_totales: u64) -> u64`: Grados enteros contenidos en los minutos totales.
- `minutos_restantes(minutos_totales: u64) -> u64`: Minutos que sobran tras quitar los grados enteros (de 0 a 59).
- `es_coordenada_valida(grados: u64, minutos: u64, maximo_grados: u64) -> bool`: Devuelve `true` cuando los minutos son menores que 60 y los grados no superan `maximo_grados`, con minutos en 0 si los grados igualan el máximo.
- `es_grado_exacto(minutos_totales: u64) -> bool`: Devuelve `true` cuando los minutos totales forman grados enteros exactos y no son cero.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo19_grados_minutos.grados_minutos_a_minutos_totales(45, 30)  // 2730
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética entera para convertir entre unidades sexagesimales. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Coordenadas geográficas reales: grados de 0 a 180, minutos de 0 a 59 y minutos totales de 0 a 10800 para una longitud completa; las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
