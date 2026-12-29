# Repetición espaciada (`edu08_repeticion_espaciada`)

## Propósito

Programa repasos con repetición espaciada simple: el intervalo se duplica al acertar con tope de 180 días y vuelve a 1 día al fallar. Funciones puras sobre `u64` y `bool`, sin capacidades (`caps: []`).
Toda división protege el denominador cero devolviendo 0.

## Funciones

- `intervalo_siguiente(intervalo_actual, acierto) -> u64` — acierto es u64: 1 si recordó, 0 si falló. Acierto: intervalo por 2 con tope 180. Fallo o intervalo 0: 1 día.
- `dias_hasta_meta(intervalo_actual, meta_dias) -> u64` — Días que faltan para que el intervalo llegue a la meta; 0 si ya la alcanzó o la superó.
- `alcanza_meta(intervalo_actual, meta_dias) -> bool` — Verdadero si la meta es mayor que 0 y el intervalo ya la alcanzó.

## Ejemplo

```blood
edu08_repeticion_espaciada.intervalo_siguiente(7, 1) == 14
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
