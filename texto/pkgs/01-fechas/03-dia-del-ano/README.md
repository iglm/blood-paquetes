# 03-dia-del-ano

## Propósito

Ordinal del día dentro del año (1..365, o 1..366 en año bisiesto).
Función pura `dia_del_ano(u64, u64, u64) -> u64`; una fecha inválida
devuelve 0.

## Ejemplo Blood

```blood
namespace ejemplo03;

fn demo() -> u64 {
    return pkg03_dia_del_ano.dia_del_ano(2024, 2, 29);
}
```

## Origen conceptual

Semántica de referencia: `datetime.date(anio, mes, dia).timetuple().tm_yday`
de la biblioteca estándar de Python. Implementación original con tabla de
acumulados; no se copió código.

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
