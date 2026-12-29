# Posición en una línea de tiempo (`his08_posicion_linea_tiempo`)

## Propósito

Ubica un evento dentro de un intervalo histórico expresando su posición multiplicada por 1000: 0 es el inicio del intervalo, 500 es justo la mitad y 1000 es el final. Los eventos fuera del intervalo se recortan a esos extremos, y un intervalo inválido (fin menor o igual que el inicio) devuelve 0 para evitar una división por cero. También ofrece la distancia en años entre dos eventos, el punto medio de un intervalo y una comprobación de anterioridad.

## Funciones

- `posicion_x1000(ano_evento: u64, ano_inicio: u64, ano_fin: u64) -> u64`: Posición del evento dentro del intervalo, multiplicada por 1000 y recortada al rango 0 a 1000; devuelve 0 si el intervalo es inválido.
- `distancia_anos(ano_a: u64, ano_b: u64) -> u64`: Distancia absoluta en años entre dos eventos, sin importar el orden.
- `punto_medio(ano_inicio: u64, ano_fin: u64) -> u64`: Año central del intervalo, con división entera; funciona también si los extremos vienen invertidos.
- `es_anterior_a(ano_evento: u64, ano_referencia: u64) -> bool`: Devuelve `true` cuando el evento ocurrió antes que el año de referencia.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his08_posicion_linea_tiempo.posicion_x1000(1500, 1000, 2000)  // 500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de ordenación y comparación de fechas de `datetime` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood está ausente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos normales (del año 1 a unos pocos miles) para el evento y los extremos del intervalo; la multiplicación intermedia por 1000 está pensada para ese dominio, no para valores cercanos a 2^64-1, y las restas y la división están guardadas.
