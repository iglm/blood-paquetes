# 13 · paginas-estimadas

## Propósito

Estimar cuántas páginas ocupa un texto a partir de su número de palabras
y de las palabras que caben en cada página. Redondea hacia arriba, porque
una página empezada ya es una página. Con una capacidad de cero no se
puede estimar y el resultado es cero. Incluye una variante con la página
habitual de doscientas cincuenta palabras y una comprobación de si el
texto cabe en un límite de páginas; la capacidad habitual es una
suposición de trabajo declarada, no un dato de ninguna maqueta concreta.

## Ejemplo

```blood
casa.doc13_paginas.paginas(251, 250)        // 2
casa.doc13_paginas.paginas_habitual(1000)   // 4
casa.doc13_paginas.cabe_en(1001, 250, 4)    // false
```

## Origen conceptual

Operaciones elementales habituales al trabajar textos con la biblioteca
estándar de Python: contar palabras y dividir redondeando hacia arriba.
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
