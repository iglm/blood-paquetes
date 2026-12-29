# Tiempo por pregunta (`edu06_tiempo_por_pregunta`)

## Propósito

Calcula el ritmo de un examen o práctica: segundos por pregunta, cuántas preguntas caben en un tiempo dado y si el tiempo alcanza. Funciones puras sobre `u64` y `bool`, sin capacidades (`caps: []`).
Toda división protege el denominador cero devolviendo 0.

## Funciones

- `segundos_por_pregunta(total_segundos, preguntas) -> u64` — División entera del tiempo total entre las preguntas; con 0 preguntas devuelve 0.
- `preguntas_en_tiempo(total_segundos, segundos_cada_una) -> u64` — Preguntas completas que caben en el tiempo total; con ritmo 0 devuelve 0.
- `alcanza_tiempo(total_segundos, preguntas, segundos_cada_una) -> bool` — Verdadero si preguntas por ritmo no supera el tiempo total.

## Ejemplo

```blood
edu06_tiempo_por_pregunta.segundos_por_pregunta(600, 20) == 30
```

## Origen y licencia

Origen conceptual: aritmética elemental de estudio y planificación, en la
línea de los cálculos que se harían con la biblioteca estándar de Python
(Python stdlib). No se copió código de Python ni de ninguna otra fuente;
la implementación Blood es original. La biblioteca estándar de Python se
distribuye bajo la licencia PSF (Python Software Foundation License);
fuente oficial: https://docs.python.org/release/3.12.0/license.html

Este paquete propio se publica bajo licencia MIT.

Nota: el compilador `blood` no está instalado en este entorno, así que el
paquete no se compiló ni se corrieron sus tests con Blood [por verificar].
Los valores de los asserts se verificaron con un espejo en Python.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
