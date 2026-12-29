# 15 · isbn13-digito-control

## Propósito

Calcular el dígito de control de un ISBN-13 a partir de sus doce primeros
dígitos y comprobar un ISBN-13 completo dado como número sin guiones,
incluido el prefijo de libro 978 o 979. Un dígito de control correcto solo
prueba que el número está bien formado; no prueba que el ISBN esté
asignado a un libro real.

## Ejemplo

```blood
casa.doc15_isbn13.digito_control(978030640615) // 7
casa.doc15_isbn13.es_valido(9780306406157)     // true
casa.doc15_isbn13.es_valido(9780306406158)     // false
```

## Origen conceptual y fuente

Algoritmo público de la especificación ISBN: los doce primeros dígitos se
multiplican alternando los pesos uno y tres desde la izquierda, se suman
los productos y el dígito de control es lo que falta para llegar a un
múltiplo de diez, con cero cuando la suma ya es múltiplo de diez. Fuente
declarada: International ISBN Agency, *ISBN Users' Manual*, séptima
edición, apéndice 1, «Calculating the Check Digit», cuya página oficial
es https://www.isbn-international.org/content/isbn-users-manual/29,
consultada el 2026-12-29. El ejemplo de los tests con la base
978929505512 y control 4 es el del propio manual. La implementación en
Blood es original, escrita para este paquete, y no copia código de
terceros.

## Licencia

El algoritmo es el procedimiento público definido por la especificación
ISBN citada arriba; no se reproduce texto ni código de esa fuente. Este
paquete no incluye material de la biblioteca estándar de Python, así que
la licencia PSF-2.0 no aplica aquí.

Blood no está instalado en esta máquina, así que los tests de `src.blood`
quedan escritos pero no ejecutados [por verificar en destino]. La
aritmética de los ejemplos se contrastó con un cálculo independiente.

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.
