# 14 · nivel-encabezado-valido

## Propósito

Comprobar si un nivel de encabezado es válido, de uno a seis, como los
encabezados de HTML y de Markdown. Además distingue el título principal,
ajusta cualquier nivel al rango válido y dice cuántos niveles más
profundos quedan por debajo de uno dado.

## Ejemplo

```blood
casa.doc14_nivel_encabezado.es_valido(6)              // true
casa.doc14_nivel_encabezado.es_valido(7)              // false
casa.doc14_nivel_encabezado.normalizar(9)             // 6
casa.doc14_nivel_encabezado.profundidad_restante(1)   // 5
```

## Origen conceptual

El rango de niveles de encabezado de uno a seis es el concepto habitual
al generar o procesar documentos HTML y Markdown, también con la
biblioteca estándar de Python. La implementación en Blood es original,
escrita para este paquete, y no copia código de terceros.

## Licencia

La referencia de Python es la licencia PSF-2.0, verificada el 2026-12-29
en la fuente oficial https://docs.python.org/es/3.13/license.html, donde
consta que el software y la documentación de Python están licenciados bajo
la «Python Software Foundation License Version 2». Esa licencia cubre
Python; este paquete no reproduce código de Python.

Blood no está instalado en esta máquina, así que los tests de `src.blood`
quedan escritos pero no ejecutados [por verificar en destino].

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.
