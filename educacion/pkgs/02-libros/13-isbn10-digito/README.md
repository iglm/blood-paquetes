# lib13_isbn10_digito

## Propósito

Calcular y comprobar el dígito de control de un ISBN-10 con
aritmética entera pura. Los nueve primeros dígitos viajan
empaquetados como `u64`; los ceros a la izquierda se pierden en el
empaquetado y se recuperan por posición (por ejemplo, `30640615`
representa `030640615`). Sin efectos, sin capacidades (`caps: []`) y
sin dependencias.

## Algoritmo

Cada uno de los nueve dígitos se multiplica por su peso —10, 9, …,
2—, se suman los productos y el dígito de control es el valor que,
sumado a esa suma, da un múltiplo de 11; equivale a
`(11 - (suma % 11)) % 11`. El resultado va de 0 a 10, y el 10 se
escribe **X** en el ISBN impreso.

## Funciones

- `digito_control(nueve: u64) -> u64` — dígito de control, de 0 a 10
  (10 significa X). Si la entrada supera los nueve dígitos devuelve
  11, valor imposible para un dígito de control, como señal de fuera
  de rango.
- `es_valido(nueve: u64, digito_dado: u64) -> bool` — verdadero si el
  dígito dado (10 para X) es el de control correcto.
- `es_x(nueve: u64) -> bool` — verdadero si el dígito de control es
  10, es decir, X al imprimir.

## Ejemplo

```blood
lib13_isbn10_digito.digito_control(30640615) == 2
lib13_isbn10_digito.es_valido(80442957, 10) == true
lib13_isbn10_digito.es_x(80442957) == true
```

Es decir: `030640615` se completa con `2`, y `080442957` se completa
con `X`.

## Origen y licencia

El algoritmo del dígito de control ISBN-10 es el descrito en los
manuales oficiales de las agencias ISBN. Es un algoritmo público y
declarado: no se usa licencia de terceros ni se copió código ni texto
de ningún manual; la implementación es original, escrita para esta
ola de paquetes, y se ofrece bajo licencia MIT propia.

El compilador `blood` no está instalado en este entorno, así que el
paquete no se compiló ni se corrieron sus pruebas con la herramienta
oficial: queda [por verificar] con `blood test`. Los valores de los
`assert` del bloque `test "casos"` se verificaron en Python.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.

Fuente oficial del algoritmo: Manual del usuario del ISBN, Agencia Internacional del ISBN (edición en español de la Agencia del ISBN española): https://agenciaisbn.es/web/archivos/Manual_ISBN_Espa_May_2012.pdf Algoritmo público; no se copió código ni texto; sin licencia de terceros que citar.
