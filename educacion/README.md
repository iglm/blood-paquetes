# 20 paquetes Blood ola 2 — educación y libros

Carril de Muse 7 de la ola 2 de blood-paquetes hacia 1.000 (2026-12-29).
Veinte paquetes originales con la receta Blood 0.0.26: cada carpeta trae
`package.blood` (`Package { name: "eduNN_…"/"libNN_…" src: "." caps: [] }`,
formato cotejado contra manifiestos reales del fork), `lib.blood` (namespace
sin `;`, funciones `pub` puras `u64`/`bool`, helpers `priv`, bloque
`test "casos"` con `assert` sin paréntesis, sin `println` ni `dbg`) y
`README.md` con ejemplo calificado y licencia.

## Grupos

- `pkgs/01-educacion/` — 01 nota porcentaje, 02 promedio ponderado,
  03 escala nota cinco, 04 asistencia, 05 créditos por horas,
  06 tiempo por pregunta, 07 nivel de lectura, 08 repetición espaciada,
  09 meta de estudio, 10 avance de curso.
- `pkgs/02-libros/` — 11 avance de libro, 12 palabras por capítulo,
  13 ISBN-10 dígito, 14 ISSN dígito, 15 páginas por día,
  16 página en rango, 17 edición siguiente, 18 precio con descuento,
  19 regalías, 20 capítulo en página.

## Licencias

Origen conceptual principal: biblioteca estándar de Python, licencia PSF
verificada en fuente oficial https://docs.python.org/release/3.12.0/license.html
con URL citada en cada README. ISBN-10 e ISSN citan la fuente oficial de su
agencia (manual ISBN de la Agencia Internacional y página del Centro
Internacional del ISSN) y declaran algoritmo público sin licencia de
terceros. Código de estos paquetes: original, MIT, sin copiar terceros.

## Pruebas, revisión y freno exacto

Freno exacto de compilación, por pieza (las 20): el binario `blood` no está
instalado en esta máquina (`command -v blood` vacío, comprobado 2026-12-29),
así que ningún paquete se compiló ni sus tests Blood se ejecutaron; no se
afirma compilación. Lo ejecutado es `pruebas-espejo.py`: parsea cada
`lib.blood` y reevalúa sus asserts con aritmética u64 chequeada
(overflow/underflow/división por cero como errores): 20 paquetes, 184/184
asserts correctos, sin hallazgos mecánicos tras las correcciones.

Revisor en frío distinto de los productores: APTO CON CORRECCIONES
(semántica y valores correctos en los 20; correcciones de consistencia de
`;`, fuente oficial en ISBN/ISSN y dominio seguro declarado). Correcciones
aplicadas y reverificadas mecánicamente con el espejo a cero hallazgos.
Compilación y tests Blood quedan [por verificar] donde haya toolchain
Blood 0.0.26.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin
gastar, sin Bing. Muse 1 integra.
