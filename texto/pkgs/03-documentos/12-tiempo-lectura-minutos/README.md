# 12 · tiempo-lectura-minutos

## Propósito

Estimar los minutos de lectura de un texto a partir de su número de
palabras y un ritmo en palabras por minuto. Redondea hacia arriba, porque
un minuto empezado ya se consume. Con un ritmo de cero no se puede estimar
y el resultado es cero. Incluye una variante con el ritmo habitual de
doscientas palabras por minuto y una comprobación de si el texto cabe en
un límite de minutos; el ritmo habitual es una suposición de trabajo
declarada, no un dato medido de ningún lector concreto.

## Ejemplo

```blood
casa.doc12_tiempo_lectura.minutos(201, 200)   // 2
casa.doc12_tiempo_lectura.minutos_habitual(1000) // 5
casa.doc12_tiempo_lectura.cabe_en(1001, 200, 5)  // false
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
