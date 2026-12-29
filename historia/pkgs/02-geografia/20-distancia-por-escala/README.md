# Distancia por escala (`geo20_distancia_por_escala`)

## Propósito

Convierte distancias medidas sobre un mapa a distancias reales en el terreno usando la escala numérica 1:`denominador_escala`, y también hace la conversión inversa. La distancia sobre el mapa se mide en milímetros y la real se devuelve en metros o en kilómetros multiplicados por 100 para conservar dos decimales con aritmética entera (250 significa 2,50 km), siempre con redondeo mitad arriba. Una escala con denominador 0 no existe: la conversión inversa devuelve 0 y la comprobación de escala detallada devuelve `false`, para evitar una división por cero.

## Funciones

- `distancia_real_metros(mapa_mm: u64, denominador_escala: u64) -> u64`: Distancia real en metros de una medida en milímetros sobre el mapa.
- `distancia_mapa_mm(real_metros: u64, denominador_escala: u64) -> u64`: Milímetros sobre el mapa que representan una distancia real en metros; devuelve 0 si el denominador es 0.
- `distancia_real_km_x100(mapa_mm: u64, denominador_escala: u64) -> u64`: Distancia real en kilómetros multiplicada por 100.
- `es_escala_detallada(denominador_escala: u64) -> bool`: Devuelve `true` cuando el denominador es mayor que 0 y no supera 25000, como en las cartas topográficas detalladas.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo20_distancia_por_escala.distancia_real_metros(50, 50000)  // 2500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética racional exacta de `fractions` aplicadas a razones de escala y conversión de unidades. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Medidas sobre mapas reales (de 0 a unos pocos miles de milímetros), denominadores de escala cartográfica habituales (de 1000 a 1000000) y distancias reales de hasta unos pocos miles de kilómetros; las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
