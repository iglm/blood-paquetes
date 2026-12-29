# 01-bisiesto

## Propósito

Determinar si un año del calendario gregoriano proléptico es bisiesto y
cuántos días tiene el año. Funciones puras: `es_bisiesto(u64) -> bool` y
`dias_en_anio(u64) -> u64`. Dominio: año >= 1.

## Ejemplo Blood

```blood
namespace ejemplo01;

fn demo() -> bool {
    return pkg01_bisiesto.es_bisiesto(2024);
}
```

## Origen conceptual

Semántica de referencia: `calendar.isleap(anio)` de la biblioteca estándar
de Python. Implementación original a partir de la regla gregoriana
(divisible por 4, salvo siglos no divisibles por 400); no se copió código.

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
