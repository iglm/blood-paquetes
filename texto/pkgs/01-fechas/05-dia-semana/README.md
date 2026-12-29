# 05-dia-semana

## Propósito

Día de la semana de una fecha gregoriana, derivado del conteo civil de
días módulo 7 con ancla en 1970-01-01 (jueves). Funciones puras
`dia_semana(i64, i64, i64) -> i64` (0 = lunes .. 6 = domingo) y
`dia_semana_iso(...) -> i64` (1 = lunes .. 7 = domingo). Dominio:
año >= 1 y fechas válidas.

## Ejemplo Blood

```blood
namespace ejemplo05;

fn demo() -> i64 {
    return pkg05_dia_semana.dia_semana(2024, 1, 1);
}
```

## Origen conceptual

Semántica de referencia: `datetime.date.weekday()` (lunes = 0) e
`isoweekday()` (lunes = 1) de la biblioteca estándar de Python.
Implementación original; no se copió código.

## Licencia y origen

Código Blood original, escrito para este paquete sin copiar código de
terceros. El origen es solo conceptual: la biblioteca estándar de Python
(`datetime`/`calendar`) define la semántica de referencia indicada arriba.

La licencia de Python (PSF-2.0, Python Software Foundation License
Version 2) se verificó en la fuente oficial de Python:
https://docs.python.org/release/3.12.0/license.html
Esa página oficial indica que el software y la documentación de Python
están licenciados bajo el PSF License Agreement. Nota de precisión: el
identificador SPDX `PSF-2.0` como tal no aparece literal en esa página
[por verificar en python.org]; lo verificado allí es el PSF License
Agreement.

Blood no está instalado en este entorno (`which blood` vacío), por lo que
la compilación y la ejecución de los tests están [por verificar]. Los
valores esperados se cotejaron con `datetime`/`calendar` de Python local.

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.
