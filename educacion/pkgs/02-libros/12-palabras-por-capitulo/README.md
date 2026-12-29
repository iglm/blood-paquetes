# lib12_palabras_por_capitulo

## Propósito

Estimar la estructura de un manuscrito con aritmética entera pura:
promedio de palabras por capítulo, capítulos estimados a un ritmo
objetivo y palabras sobrantes. Sin efectos, sin capacidades
(`caps: []`) y sin dependencias.

## Funciones

- `palabras_por_capitulo(palabras: u64, capitulos: u64) -> u64` —
  promedio entero de palabras por capítulo, truncado hacia abajo.
  Con cero capítulos devuelve 0 (guarda contra división por cero).
- `capitulos_estimados(palabras: u64, objetivo_por_capitulo: u64) -> u64`
  — capítulos necesarios al ritmo objetivo, redondeando hacia arriba:
  un capítulo empezado cuenta como capítulo. Con objetivo cero
  devuelve 0.
- `palabras_sobrantes(palabras: u64, por_capitulo: u64) -> u64` —
  palabras que sobran tras llenar capítulos completos al ritmo dado.
  Con ritmo cero devuelve 0.

## Ejemplo

```blood
lib12_palabras_por_capitulo.palabras_por_capitulo(60000, 12) == 5000
lib12_palabras_por_capitulo.capitulos_estimados(60001, 5000) == 13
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
