# 11 · conteo-palabras-estimado

## Propósito

Estimar cuántas palabras tiene un texto cuando solo se conoce su número de
caracteres y una media de caracteres por palabra. La estimación redondea
hacia arriba, porque una palabra empezada ya es una palabra. Con una media
de cero no se puede estimar y el resultado es cero. Incluye una variante
con la media habitual de seis caracteres por palabra, contando el espacio
que separa una palabra de la siguiente; esa media es una suposición de
trabajo declarada, no un dato medido de ningún corpus.

## Ejemplo

```blood
casa.doc11_conteo_palabras.estimar(61, 6)        // 11
casa.doc11_conteo_palabras.estimar_habitual(600) // 100
casa.doc11_conteo_palabras.es_estimable(0)       // false
```

## Origen conceptual

Operaciones elementales habituales al trabajar textos con la biblioteca
estándar de Python: contar caracteres y dividir redondeando hacia arriba.
La implementación en Blood es original, escrita para este paquete, y no
copia código de terceros.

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
