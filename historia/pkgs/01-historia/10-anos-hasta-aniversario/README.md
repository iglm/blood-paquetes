# Años hasta el próximo aniversario (`his10_anos_hasta_aniversario`)

## Propósito

Calcula cuántos años faltan para el próximo aniversario de un evento histórico según un periodo dado (cada 10 años, cada 25, cada 100, etc.), si el año de referencia es año de aniversario, en qué año cae el próximo y cuántos aniversarios completos se han cumplido. Un periodo de 0 es inválido: las funciones devuelven 0 o `false` sin dividir ni aplicar el módulo por cero. Si el evento aún no ha ocurrido, los años que faltan son los que quedan hasta el propio año del evento.

## Funciones

- `anos_hasta_aniversario(ano_evento: u64, ano_actual: u64, periodo: u64) -> u64`: Años que faltan para el próximo aniversario según el periodo; devuelve 0 si el año actual ya es de aniversario o si el periodo es 0.
- `es_ano_aniversario(ano_evento: u64, ano_actual: u64, periodo: u64) -> bool`: Devuelve `true` cuando el año actual es múltiplo del periodo desde el evento; devuelve `false` si el periodo es 0 o el evento aún no ha ocurrido.
- `proximo_aniversario(ano_evento: u64, ano_actual: u64, periodo: u64) -> u64`: Año del próximo aniversario, incluido el actual si ya lo es; devuelve 0 si el periodo es 0.
- `aniversarios_cumplidos(ano_evento: u64, ano_actual: u64, periodo: u64) -> u64`: Aniversarios completos transcurridos desde el evento; devuelve 0 si el periodo es 0 o el evento aún no ha ocurrido.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his10_anos_hasta_aniversario.anos_hasta_aniversario(1819, 2026, 100)  // 93
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética modular y de calendario de `calendar` y de diferencia entre fechas de `datetime`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos y de referencia normales (del año 1 a unos pocos miles) y periodos de aniversario acotados (1, 5, 10, 25, 50, 100); el módulo y la división solo se aplican con periodo distinto de cero y las restas están guardadas.
