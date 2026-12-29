# lib15_paginas_por_dia

## Propósito

Planificar el ritmo de lectura de un libro con aritmética entera
pura: páginas por día necesarias para un plazo, días para terminar a
un ritmo dado y si ese ritmo alcanza. Sin efectos, sin capacidades
(`caps: []`) y sin dependencias.

## Funciones

- `paginas_por_dia(paginas: u64, dias: u64) -> u64` — páginas por día
  necesarias, redondeando hacia arriba (techo). Con plazo cero
  devuelve 0 (guarda contra división por cero).
- `dias_para_terminar(paginas: u64, por_dia: u64) -> u64` — días
  necesarios al ritmo dado, redondeando hacia arriba. Con ritmo cero
  devuelve 0.
- `alcanza(paginas: u64, por_dia: u64, dias: u64) -> bool` —
  verdadero si el ritmo alcanza para terminar dentro del plazo. Sin
  páginas por leer siempre alcanza; con ritmo cero y páginas
  pendientes, nunca.

## Ejemplo

```blood
lib15_paginas_por_dia.paginas_por_dia(300, 7) == 43
lib15_paginas_por_dia.dias_para_terminar(301, 20) == 16
lib15_paginas_por_dia.alcanza(300, 20, 15) == true
```

## Origen y licencia

Implementación original escrita para esta ola de paquetes. La
aritmética entera sigue las convenciones habituales de la biblioteca
estándar de Python, bajo licencia PSF:
https://docs.python.org/release/3.12.0/license.html
No se copió código de terceros. Este paquete se ofrece bajo licencia
MIT propia.

El compilador `blood` no está instalado en este entorno, así que el
paquete no se compiló ni se corrieron sus pruebas con la herramienta
oficial: queda [por verificar] con `blood test`. Los valores de los
`assert` del bloque `test "casos"` se verificaron en Python.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
