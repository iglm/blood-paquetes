# lib11_avance_libro

## Propósito

Medir el avance de lectura de un libro con aritmética entera pura:
porcentaje leído, páginas restantes y si ya se terminó. Sin efectos,
sin capacidades (`caps: []`) y sin dependencias.

## Funciones

- `avance_porcentaje(leidas: u64, total: u64) -> u64` — porcentaje
  entero leído, de 0 a 100, truncado hacia abajo. Con `total` cero
  devuelve 0 (guarda contra división por cero); si `leidas` supera el
  total, satura en 100.
- `paginas_restantes(leidas: u64, total: u64) -> u64` — páginas que
  faltan; 0 si ya se alcanzó o superó el total.
- `terminado(leidas: u64, total: u64) -> bool` — verdadero solo si el
  libro tiene páginas y ya se leyeron todas.

## Ejemplo

```blood
lib11_avance_libro.avance_porcentaje(150, 300) == 50
lib11_avance_libro.paginas_restantes(120, 300) == 180
lib11_avance_libro.terminado(300, 300) == true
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
