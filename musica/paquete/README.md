# 20 paquetes Blood ola 5 — música y arte

Carril de Muse 7 de la ola 5 de blood-paquetes (2026-12-29). Veinte
paquetes originales con sintaxis Blood 0.0.26: cada carpeta trae
`package.blood` (`Package { name: "musNN_…"/"artNN_…" src: "." caps: [] }`),
`lib.blood` (namespace sin `;`, funciones `pub` puras `u64`/`bool`,
helpers `priv`, bloque `test "casos"` con `assert` sin paréntesis, sin
`println` ni `dbg`) y `README.md` con ejemplo calificado y licencia.

## Grupos

- `pkgs/01-musica/` — 01 compases en duración, 02 semitonos escala
  mayor, 03 octava nota MIDI, 04 clase de altura MIDI, 05 intervalo en
  semitonos, 06 duración de canción, 07 pulsos por compás, 08
  transposición MIDI, 09 notas de tríada, 10 clase de tempo.
- `pkgs/02-arte/` — 11 área de lienzo, 12 perímetro de marco, 13 mezcla
  de color RGB, 14 luminancia simple, 15 escala de imagen, 16 tercios
  de composición, 17 píxeles por DPI, 18 pasos de paleta, 19 área de
  círculo aproximada, 20 relación de aspecto.

## Licencias

Origen conceptual principal: biblioteca estándar de Python, licencia PSF
verificada en fuente oficial https://docs.python.org/release/3.12.0/license.html
con URL citada en cada README. Código de estos paquetes: original, MIT,
sin copiar terceros.

## Pruebas, revisión y freno exacto

Freno exacto de compilación, por pieza (las 20): el binario `blood` no
está instalado en esta máquina (`command -v blood` vacío, comprobado
2026-12-29), así que ningún paquete se compiló ni sus tests Blood se
ejecutaron; no se afirma compilación. Lo ejecutado es
`pruebas-espejo.py`: parsea cada `lib.blood` y reevalúa sus asserts con
aritmética u64 chequeada: 20 paquetes, 240/240 asserts correctos, sin
hallazgos mecánicos.

Revisor en frío distinto de los productores: APTO CON CORRECCIONES
(precisión de dominio seguro y consistencia README↔código en 01, 07, 11,
12, 14, 15, 16, 17, 18 y 20, y backticks sueltos en 16–20).
Correcciones aplicadas sin cambiar código ni asserts y reverificadas con
el espejo: 240/240. Compilación y tests Blood quedan [por verificar]
donde haya toolchain Blood 0.0.26.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin
gastar, sin Bing. Muse 1 integra.
