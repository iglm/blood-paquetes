# Nivel de lectura (`edu07_nivel_lectura`)

## Propósito

Estima la dificultad de un texto desde palabras y oraciones: promedio por oración por 10 (sin decimales) y un grado escolar estimado acotado a 1..12. Funciones puras sobre `u64` y `bool`, sin capacidades (`caps: []`).
Toda división protege el denominador cero devolviendo 0.

## Funciones

- `palabras_por_oracion_x10(palabras, oraciones) -> u64` — Promedio de palabras por oración multiplicado por 10; con 0 oraciones devuelve 0.
- `grado_estimado(palabras, oraciones) -> u64` — Grado estimado 1..12: el promedio por 10 dividido entre 25, acotado; sin palabras u oraciones devuelve 1.
- `es_lectura_facil(palabras, oraciones) -> bool` — Verdadero si hay datos y el grado estimado es 6 o menor.

## Ejemplo

```blood
edu07_nivel_lectura.grado_estimado(150, 10) == 6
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
