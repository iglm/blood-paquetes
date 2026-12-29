# 04-dias-entre-fechas

## Propósito

Diferencia en días entre dos fechas gregorianas, con signo, mediante un
algoritmo civil: cada fecha se convierte a un conteo lineal de días
(era de 400 años, año dentro de la era, día del año de cálculo que empieza
en marzo) y se restan los conteos. Funciones puras
`dias_desde_epoch(i64, i64, i64) -> i64` (días desde 1970-01-01) y
`dias_entre(...) -> i64`. Dominio: año >= 1 y fechas válidas; con año >= 1
la división entera truncada coincide con la división piso que el algoritmo
necesita.

## Ejemplo Blood

```blood
namespace ejemplo04;

fn demo() -> i64 {
    return pkg04_dias_entre_fechas.dias_entre(2024, 1, 1, 2025, 1, 1);
}
```

## Origen conceptual

Semántica de referencia: la resta de `datetime.date` de la biblioteca
estándar de Python (`(date2 - date1).days`) y su ordinal. El algoritmo
civil es matemática calendárica clásica rederivada aquí; implementación
original, sin copiar código de terceros.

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
