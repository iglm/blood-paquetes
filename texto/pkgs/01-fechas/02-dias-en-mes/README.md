# 02-dias-en-mes

## Propósito

Cantidad de días de un mes dado un año y un mes (1..12). Función pura
`dias_en_mes(u64, u64) -> u64`; un mes fuera de rango devuelve 0.

## Ejemplo Blood

```blood
namespace ejemplo02;

fn demo() -> u64 {
    return pkg02_dias_en_mes.dias_en_mes(2024, 2);
}
```

## Origen conceptual

Semántica de referencia: `calendar.monthrange(anio, mes)` de la biblioteca
estándar de Python, cuyo segundo valor es la cantidad de días del mes.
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
