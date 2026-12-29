# Avance de curso (`edu10_avance_curso`)

## Propósito

Mide el avance de un curso por lecciones: porcentaje completado, lecciones restantes y días para terminar a un ritmo diario. Funciones puras sobre `u64` y `bool`, sin capacidades (`caps: []`).
Toda división protege el denominador cero devolviendo 0.

## Funciones

- `avance_porcentaje(completadas, total) -> u64` — Porcentaje entero completado, acotado a 100; con total 0 devuelve 0.
- `lecciones_restantes(completadas, total) -> u64` — Lecciones que faltan; 0 si ya se completó o se superó el total.
- `dias_para_terminar(completadas, total, lecciones_por_dia) -> u64` — Días para terminar las restantes al ritmo dado, con techo; ritmo 0 o curso terminado devuelve 0.

## Ejemplo

```blood
edu10_avance_curso.avance_porcentaje(5, 20) == 25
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
