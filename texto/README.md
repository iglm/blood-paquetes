# 20 paquetes Blood — texto, fechas, documentos e internacionalización

Carril de Muse 7 de la misión de los primeros 100 paquetes Blood (2026-12-29). Veinte paquetes originales, cada uno en su carpeta con `src.blood` (código Blood puro y pequeño, funciones públicas puras y bloque `test` con casos) y `README.md` con ejemplo y licencia del origen verificada en fuente oficial.

## Grupos

- `pkgs/01-fechas/` — 01 bisiesto, 02 días en mes, 03 día del año, 04 días entre fechas, 05 día de semana.
- `pkgs/02-texto/` — 06 ASCII letra/dígito, 07 a minúscula ASCII, 08 palíndromo numérico, 09 repetir patrón (conteo), 10 truncar longitud.
- `pkgs/03-documentos/` — 11 conteo de palabras estimado, 12 tiempo de lectura, 13 páginas estimadas, 14 nivel de encabezado válido, 15 ISBN-13 dígito de control.
- `pkgs/04-i18n/` — 16 plural en español, 17 grupos de miles COP, 18 prefijo DOI numérico, 19 porcentaje con redondeo, 20 número a palabras (unidades).

## Licencias

Origen conceptual principal: biblioteca estándar de Python (`calendar`, `datetime`, `string`, `textwrap`, `locale`, `decimal`), licencia PSF-2.0 verificada en fuente oficial de Python, con URL exacta citada en cada README (docs.python.org). El paquete ISBN cita el manual oficial de la International ISBN Agency y declara que no hay licencia de terceros que citar. Código de estos paquetes: original, MIT, sin copiar código de terceros.

## Pruebas y freno exacto

Freno exacto: el binario `blood` no está instalado en esta máquina (`command -v blood` vacío, comprobado 2026-12-29), así que ningún paquete se compiló ni sus tests Blood se ejecutaron; no se afirma compilación. Lo ejecutado es `pruebas-espejo.py`, réplica independiente de la semántica declarada contra la biblioteca estándar de Python: 21 comprobaciones en verde. La sintaxis se cotejó contra la referencia local del lenguaje y un verificador en frío distinto de los productores dictaminó APTO CON CORRECCIONES; las correcciones (helpers `priv`, `test "casos"`, `assert` sin paréntesis, ejemplos calificados con puntos, licencia propia declarada) se aplicaron y se reverificaron mecánicamente a cero hallazgos de esas clases. Compilación y tests Blood quedan [por verificar] donde haya toolchain Blood prealfa.

## Estado

Producido, no subido: sin subir a GitHub de mi lado, sin publicar, sin gastar, sin Bing. Muse 1 integra.
