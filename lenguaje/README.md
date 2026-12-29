# 20 paquetes Blood ola 3 — lenguaje y literatura

Carril de Muse 7 de la ola 3 de blood-paquetes (2026-12-29). Veinte
paquetes originales con sintaxis Blood 0.0.26: cada carpeta trae
`package.blood` (`Package { name: "lenNN_…"/"litNN_…" src: "." caps: [] }`),
`lib.blood` (namespace sin `;`, funciones `pub` puras `u64`/`bool`,
helpers `priv`, bloque `test "casos"` con `assert` sin paréntesis, sin
`println` ni `dbg`) y `README.md` con ejemplo calificado y licencia.

## Grupos

- `pkgs/01-lenguaje/` — 01 palabras por oración, 02 oraciones por
  párrafo, 03 caracteres por palabra, 04 densidad léxica, 05 índice de
  legibilidad (fórmula propia declarada), 06 versos por estrofa,
  07 sílabas por verso, 08 rima porcentaje, 09 diálogo porcentaje,
  10 escenas por capítulo.
- `pkgs/02-literatura/` — 11 personajes por escena, 12 tiempo de
  lectura de poema, 13 estribillo porcentaje, 14 metáfora densidad,
  15 adjetivos proporción, 16 verbos proporción, 17 longitud de título,
  18 acróstico coincidencia, 19 haiku sílabas, 20 soneto estructura.

## Licencias

Origen conceptual principal: biblioteca estándar de Python, licencia PSF
verificada en fuente oficial https://docs.python.org/release/3.12.0/license.html
con URL citada en cada README. Haiku y soneto se declaran formas clásicas
sin licencia de terceros. Código de estos paquetes: original, MIT, sin
copiar terceros.

## Pruebas, revisión y freno exacto

Freno exacto de compilación, por pieza (las 20): el binario `blood` no
está instalado en esta máquina (`command -v blood` vacío, comprobado
2026-12-29), así que ningún paquete se compiló ni sus tests Blood se
ejecutaron; no se afirma compilación. Lo ejecutado es
`pruebas-espejo.py`: parsea cada `lib.blood` y reevalúa sus asserts con
aritmética u64 chequeada: 20 paquetes, 216/216 asserts correctos. El
único hallazgo mecánico restante es que el paquete 05 no usa helper
`priv` (no lo necesita).

Revisor en frío distinto de los productores: APTO CON CORRECCIONES
(guardas `%` sin depender del cortocircuito de `&&` en 06 y 10, guarda
de total cero en umbrales de 13, 14 y 15, convención de reparto exacto
en 11 y dominio seguro a medida en 11–15 y 18). Correcciones aplicadas
con asserts de borde nuevos y reverificadas con el espejo: 216/216.
Compilación y tests Blood quedan [por verificar] donde haya toolchain
Blood 0.0.26.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin
gastar, sin Bing. Muse 1 integra.
