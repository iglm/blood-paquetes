# INTERFAZ — programita tipo RStudio para Blood / RStudio-like app for Blood

## ES
Diseño bilingüe, sin humo. Paneles: consola (REPL sobre r-core),
editor de scripts `.blood`, entorno (variables y vectores vivos),
gráficos (salida SVG/PNG desde datos) y ayuda (fichas por función).

Fases: 1) hoy, núcleo r-core + consola web estática que evalúa un
subconjunto documentado en el navegador o vía Go compilando Blood;
2) editor con resaltado y ejecución por bloques; 3) entorno y
gráficos; 4) ayuda y paquetes. Blood hoy: núcleo y pruebas.
Go hoy: servidor local y puente al compilador. Web hoy: interfaz.
No se promete compatibilidad total con R ni paquetes CRAN.

## EN
Bilingual design, no smoke. Panes: console (REPL over r-core),
script editor, environment (live variables/vectors), plots
(SVG/PNG from data), and help (per-function cards).

Phases: 1) today, r-core plus a static web console evaluating a
documented subset, or Go bridging to the Blood compiler;
2) editor with highlighting and block execution; 3) environment
and plots; 4) help and packages. No full R or CRAN compatibility
is promised.
