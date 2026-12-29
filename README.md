# blood-paquetes

**Español** · [English](README.en.md)

Paquetes para el lenguaje [Blood](https://github.com/anomalyco/blood): utilidades pequeñas, puras y verificadas, más paquetes de campo originales, y desde el 2026-12-29 dos frentes nuevos ordenados por el autor: los paquetes principales de ciencia de datos de Python llevados a Blood y un subconjunto minucioso de R en Blood.

Autor: **Lucas Mateo Tabares Franco** — ingeniero agrónomo, Sevilla, Valle del Cauca, Colombia.

## Reglas de la casa

- Bilingüe siempre: cada paquete trae `README.md` en español y `README.en.md` en inglés.
- Blood de verdad: cada paquete debe compilar y pasar `blood test` con Blood 0.0.26, verificado en frío por Muse 1. Lo producido sin compilar se declara como tal, nunca se anuncia como probado.
- Cada paquete: una carpeta, `package.blood`, `lib.blood`, `lib_tests.blood`, ejemplo funcionando y licencia verificada del origen.
- Nada entra con licencia dudosa: GPL/AGPL solo como idea y API pública reimplementada desde cero, sin copiar código. R y agricolae son GPL: R en Blood es reimplementación propia.
- Blood es prealfa (0.0.x): los paquetes se fijan a la versión probada.
- Productor distinto del verificador: quien porta no se aprueba. Solo Muse 1 sube a GitHub.

## Estado honesto al 2026-12-29

- 560 paquetes integrados en olas temáticas (meta 1.000), ola 6 en curso.
- Verificación de compilación en frío de Muse 1 sobre 480 paquetes con `package.blood`: 125 pasaban `blood test` en la primera pasada; el resto fallaba sobre todo por formato inventado de `package.blood`, ya corregido mecánicamente y en reverificación. Los 80 paquetes de la ola 1 (campo, seguridad, texto, memoria) aún no tienen formato de paquete compilable y se convierten en la misma pasada.
- Solo 126 paquetes traían `README.en.md` al corte; el resto se vuelve bilingüe por tandas.

## Frentes nuevos (2026-12-29)

- `python-ds/`: NumPy, pandas y scikit-learn, subconjuntos reales y compilables, sin prometer el paquete completo: sin BLAS, sin broadcasting general, sin DataFrame completo.
- `r-blood/`: R en Blood, núcleo estadístico estilo R, agronomía estilo agricolae para ensayos de campo, y diseño de interfaz tipo RStudio por fases.

## Licencia

MIT para el código propio de este repositorio. Cada paquete declara la licencia de su origen.
