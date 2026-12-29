# 20 paquetes Blood ola 4 — historia y geografía

Carril de Muse 7 de la ola 4 de blood-paquetes (2026-12-29). Veinte
paquetes originales con sintaxis Blood 0.0.26: cada carpeta trae
`package.blood` (`Package { name: "hisNN_…"/"geoNN_…" src: "." caps: [] }`),
`lib.blood` (namespace sin `;`, funciones `pub` puras `u64`/`bool`,
helpers `priv`, bloque `test "casos"` con `assert` sin paréntesis, sin
`println` ni `dbg`) y `README.md` con ejemplo calificado y licencia.

## Grupos

- `pkgs/01-historia/` — 01 siglo de año, 02 década de año, 03 milenio
  de año, 04 generaciones entre años, 05 duración de reinado, 06
  antigüedad desde año, 07 centenario de evento, 08 posición en línea
  de tiempo, 09 duración de conflicto, 10 años hasta aniversario.
- `pkgs/02-geografia/` — 11 densidad de población, 12 escala de mapa,
  13 diferencia de husos, 14 zona por latitud, 15 clase de altitud, 16
  área de territorio, 17 perímetro de territorio, 18 crecimiento de
  población, 19 grados y minutos, 20 distancia por escala.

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
aritmética u64 chequeada: 20 paquetes, 232/232 asserts correctos, sin
hallazgos mecánicos.

Revisor en frío distinto de los productores: APTO CON CORRECCIONES
(helper `priv` ausente en 07, 09, 10, 14, 16, 17 y 19, y precisión del
dominio seguro en 13). Correcciones aplicadas sin cambiar resultados ni
asserts y reverificadas con el espejo: 232/232. Compilación y tests
Blood quedan [por verificar] donde haya toolchain Blood 0.0.26.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin
gastar, sin Bing. Muse 1 integra.
