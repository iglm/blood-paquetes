# Meta de estudio (`edu09_meta_estudio`)

## Propósito

Sigue una meta semanal de estudio en minutos: cuánto falta, si ya se cumplió y el porcentaje alcanzado. Funciones puras sobre `u64` y `bool`, sin capacidades (`caps: []`).
Toda división protege el denominador cero devolviendo 0.

## Funciones

- `minutos_restantes(meta_semanal, minutos_hechos) -> u64` — Minutos que faltan para la meta; 0 si ya se cumplió o se superó.
- `cumple_meta(meta_semanal, minutos_hechos) -> bool` — Verdadero si la meta es mayor que 0 y los minutos hechos la alcanzan.
- `porcentaje_meta(meta_semanal, minutos_hechos) -> u64` — Porcentaje cumplido acotado a 100; con meta 0 devuelve 0.

## Ejemplo

```blood
edu09_meta_estudio.minutos_restantes(300, 120) == 180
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
