# Centenario de un evento (`his07_centenario_de_evento`)

## Propósito

Trabaja con el centenario de un evento histórico: en qué año se cumplen cien años del evento, cuántos años faltan para ese centenario, si ya pasó, si el año de referencia es exactamente el del centenario y cuántos centenarios completos se han cumplido desde el evento. Si el centenario ya se alcanzó, los años que faltan son 0.

## Funciones

- `ano_centenario(ano_evento: u64) -> u64`: Año en que se cumplen cien años del evento.
- `anos_para_centenario(ano_evento: u64, ano_actual: u64) -> u64`: Años que faltan para el centenario; devuelve 0 si ya se alcanzó o se superó.
- `ya_paso_centenario(ano_evento: u64, ano_actual: u64) -> bool`: Devuelve `true` cuando el año actual alcanza o supera el año del centenario.
- `es_ano_centenario(ano_evento: u64, ano_actual: u64) -> bool`: Devuelve `true` solo cuando el año actual es exactamente el del centenario.
- `centenarios_cumplidos(ano_evento: u64, ano_actual: u64) -> u64`: Centenarios completos transcurridos desde el evento; devuelve 0 si el evento aún no ha ocurrido.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his07_centenario_de_evento.anos_para_centenario(1950, 2026)  // 24
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética de años de `datetime` y de manejo de calendario de `calendar`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos y de referencia normales (del año 1 a unos pocos miles), de modo que sumar 100 al año del evento queda muy lejos del límite de `u64`; las restas están guardadas para no restar nunca un mayor de un menor.
