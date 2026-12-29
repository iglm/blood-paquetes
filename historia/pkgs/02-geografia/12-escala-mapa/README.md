# Escala de mapa (`geo12_escala_mapa`)

## Propósito

Convierte distancias entre un mapa y el terreno según la escala 1:N, donde N es el denominador (por ejemplo, 50000 para 1:50000). La distancia sobre el mapa se mide en milímetros y la distancia real se devuelve en metros, con redondeo mitad arriba. Un denominador de 0 es una escala inválida: la distancia en el mapa devuelve 0 y la comprobación de escala grande devuelve `false`, para evitar una división por cero. Una escala es «grande» cuando su denominador no supera el umbral dado (denominador menor, mayor detalle).

## Funciones

- `distancia_real_m(mapa_mm: u64, denominador: u64) -> u64`: Distancia real en metros que representan `mapa_mm` milímetros en un mapa 1:`denominador`, con redondeo mitad arriba.
- `distancia_mapa_mm(real_m: u64, denominador: u64) -> u64`: Milímetros en el mapa que representan `real_m` metros reales en una escala 1:`denominador`, con redondeo mitad arriba. Devuelve 0 si `denominador` es 0.
- `es_escala_grande(denominador: u64, umbral: u64) -> bool`: Devuelve `true` cuando el denominador es válido (no cero) y no supera `umbral`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo12_escala_mapa.distancia_real_m(10, 50000)  // 500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de razón y proporción de `fractions` y de redondeo de `decimal`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Distancias de mapa de hasta miles de milímetros, denominadores de escala cartográfica habitual (de 1000 a unos pocos millones) y distancias reales de hasta millones de metros; las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
