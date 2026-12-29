# Crecimiento de población (`geo18_crecimiento_poblacion`)

## Propósito

Mide el crecimiento de la población de un territorio entre dos momentos: cuánto creció en habitantes, qué porcentaje representa ese crecimiento y cuántos habitantes habría tras un periodo con una tasa dada. El porcentaje se expresa multiplicado por 100 para conservar dos decimales con aritmética entera (5000 significa 50,00 %). Si la población final no supera a la inicial, el crecimiento devuelto es 0, y si la población inicial es 0 el porcentaje devuelto es 0, para evitar restas que desborden `u64` y divisiones por cero.

## Funciones

- `crecimiento_absoluto(poblacion_inicial: u64, poblacion_final: u64) -> u64`: Habitantes ganados; devuelve 0 si la población no creció.
- `crecimiento_porcentual_x100(poblacion_inicial: u64, poblacion_final: u64) -> u64`: Crecimiento porcentual multiplicado por 100, con redondeo mitad arriba; devuelve 0 si la población inicial es 0 o si no hubo crecimiento.
- `poblacion_proyectada_un_periodo(poblacion_inicial: u64, tasa_porcentual_x100: u64) -> u64`: Población tras un periodo aplicando la tasa porcentual en formato x100, con redondeo mitad arriba.
- `es_crecimiento_positivo(poblacion_inicial: u64, poblacion_final: u64) -> bool`: Devuelve `true` cuando la población final supera a la inicial.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo18_crecimiento_poblacion.crecimiento_porcentual_x100(1000, 1500)  // 5000
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y cambio porcentual de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Poblaciones de territorios reales (de 0 a unos pocos miles de millones de habitantes) y tasas porcentuales x100 acotadas (hasta unos pocos miles, es decir decenas de por ciento por periodo); las multiplicaciones intermedias están pensadas para ese dominio, no para valores cercanos a 2^64-1.
