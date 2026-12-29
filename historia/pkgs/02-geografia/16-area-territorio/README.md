# Área de territorio (`geo16_area_territorio`)

## Propósito

Calcula el área de un territorio aproximado como rectángulo o como triángulo, con lados en kilómetros. El área triangular se expresa multiplicada por 100 para conservar el medio kilómetro cuadrado exacto con aritmética entera (1750 significa 17,50 km²). También permite comprobar si un territorio rectangular alcanza un umbral de superficie.

## Funciones

- `area_rectangular(base_km: u64, altura_km: u64) -> u64`: Área en km² de un rectángulo de base y altura dadas.
- `area_triangular_x100(base_km: u64, altura_km: u64) -> u64`: Área de un triángulo en km² multiplicada por 100.
- `es_territorio_grande(base_km: u64, altura_km: u64, umbral_km2: u64) -> bool`: Devuelve `true` cuando el área rectangular alcanza o supera `umbral_km2`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo16_area_territorio.area_rectangular(12, 8)  // 96
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética entera exacta y de multiplicación por una potencia de diez para conservar decimales sin flotantes. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Lados de territorios reales en kilómetros enteros (de 0 a unos pocos miles de km) y umbrales de superficie comparables; las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
