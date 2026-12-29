# 20 paquetes Blood ola 6 — idiomas y comunicación

Carril de Muse 7 de la ola 6 de blood-paquetes (2026-12-29). Veinte
paquetes originales con sintaxis Blood 0.0.26: cada carpeta trae
`package.blood` (`Package { name: "idiNN_…"/"comNN_…" src: "." caps: [] }`),
`lib.blood` (namespace sin `;`, funciones `pub` puras `u64`/`bool`,
helpers `priv`, bloque `test "casos"` con `assert` sin paréntesis, sin
`println` ni `dbg`) y `README.md` con ejemplo calificado y licencia.

## Grupos

- `pkgs/01-idiomas/` — 01 nivel CEFR por puntaje, 02 cobertura léxica,
  03 vocabulario activo, 04 tiempo para meta de palabras, 05 aciertos
  en examen de idioma, 06 repeticiones para memorizar, 07 velocidad de
  lectura en idioma, 08 plan de palabras nuevas, 09 comprensión
  auditiva, 10 progreso de nivel.
- `pkgs/02-comunicacion/` — 11 tiempo por diapositiva, 12 palabras de
  guion, 13 segmentos SMS, 14 tasa de respuesta, 15 alcance de
  audiencia, 16 tiempo de transferencia, 17 clase de latencia, 18
  horas de reuniones por semana, 19 costo de llamada, 20 mensajes por
  hora.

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
aritmética u64 chequeada, saliendo con código distinto de cero si hay
hallazgos o asserts malos: 20 paquetes, 244/244 asserts correctos, sin
hallazgos mecánicos.

Revisor en frío distinto de los productores: APTO CON CORRECCIONES
(redondeo hacia arriba en segundos de guion 12, Mbps necesarios 16 y
minutos para mensajes 20, asserts de guarda en 03 y 16, y salida no
cero del espejo ante hallazgos). Correcciones aplicadas y reverificadas
con el espejo: 244/244. Compilación y tests Blood quedan [por verificar]
donde haya toolchain Blood 0.0.26.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin
gastar, sin Bing. Muse 1 integra.
