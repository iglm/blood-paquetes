# Clase de altitud (`geo15_clase_altitud`)

## Propósito

Clasifica una altitud sobre el nivel del mar, en metros, en clases de relieve con umbrales declarados: 0 llanura (menos de 200 m), 1 colina o meseta baja (200 a 999 m), 2 montaña media (1000 a 2499 m), 3 alta montaña (2500 a 4999 m) y 4 altitud extrema (5000 m o más). También calcula la diferencia de altitud entre dos puntos y la pendiente de un tramo como porcentaje multiplicado por 100 (1000 significa 10,00 %). Una distancia de cero devuelve pendiente 0, para evitar una división por cero. Las altitudes bajo el nivel del mar no se representan en este paquete.

## Funciones

- `clase_codigo(altitud_m: u64) -> u64`: Clase de relieve de 0 a 4 según los umbrales declarados.
- `es_alta_montana(altitud_m: u64, umbral_m: u64) -> bool`: Devuelve `true` cuando la altitud alcanza o supera el umbral dado.
- `diferencia_altitud(a_m: u64, b_m: u64) -> u64`: Diferencia absoluta de altitud entre dos puntos, en metros.
- `pendiente_x100(desnivel_m: u64, distancia_m: u64) -> u64`: Pendiente en porcentaje multiplicado por 100, con redondeo mitad arriba. Devuelve 0 si `distancia_m` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo15_clase_altitud.clase_codigo(2500)  // 3
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de clasificación por intervalos y de razón de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Altitudes terrestres reales (0 a unos 9000 m sobre el nivel del mar), desniveles y distancias de tramos reales; la multiplicación intermedia de la pendiente está pensada para ese dominio, no para valores cercanos a 2^64-1.
