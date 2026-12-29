# Densidad de población (`geo11_densidad_poblacion`)

## Propósito

Calcula la densidad de población de un territorio en habitantes por kilómetro cuadrado, expresada multiplicada por 100 para conservar dos decimales con aritmética entera (15647 significa 156,47 hab/km²). También estima la población a partir del área y una densidad dada, y permite comprobar si la densidad alcanza un umbral. Si el área es cero, la densidad devuelta es 0 y la comprobación devuelve `false`, para evitar una división por cero.

## Funciones

- `densidad_x100(poblacion: u64, area_km2: u64) -> u64`: Habitantes por km² multiplicados por 100, con redondeo mitad arriba. Devuelve 0 si `area_km2` es 0.
- `poblacion_estimada(area_km2: u64, densidad: u64) -> u64`: Población estimada para un área dada con una densidad en formato x100, con redondeo mitad arriba.
- `es_densa(poblacion: u64, area_km2: u64, umbral_x100: u64) -> bool`: Devuelve `true` cuando la densidad x100 alcanza o supera `umbral_x100`; devuelve `false` si `area_km2` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo11_densidad_poblacion.densidad_x100(123456, 789)  // 15647
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y razón de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Poblaciones y áreas de territorios reales (hasta miles de millones de habitantes y millones de km²) y densidades x100 acotadas; las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
