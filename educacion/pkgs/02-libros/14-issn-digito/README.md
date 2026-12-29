# lib14_issn_digito

## Propósito

Calcular y comprobar el dígito de control de un ISSN con aritmética
entera pura. Los siete primeros dígitos viajan empaquetados como
`u64`; los ceros a la izquierda se pierden en el empaquetado y se
recuperan por posición (por ejemplo, `378595` representa `0378595`).
Sin efectos, sin capacidades (`caps: []`) y sin dependencias.

## Algoritmo

Cada uno de los siete dígitos se multiplica por su peso —8, 7, …,
2—, se suman los productos y el dígito de control es el valor que,
sumado a esa suma, da un múltiplo de 11; equivale a
`(11 - (suma % 11)) % 11`. El resultado va de 0 a 10, y el 10 se
escribe **X** en el ISSN impreso.

## Funciones

- `digito_control(siete: u64) -> u64` — dígito de control, de 0 a 10
  (10 significa X). Si la entrada supera los siete dígitos devuelve
  11, valor imposible para un dígito de control, como señal de fuera
  de rango.
- `es_valido(siete: u64, digito_dado: u64) -> bool` — verdadero si el
  dígito dado (10 para X) es el de control correcto.
- `es_x(siete: u64) -> bool` — verdadero si el dígito de control es
  10, es decir, X al imprimir.

## Ejemplo

```blood
lib14_issn_digito.digito_control(378595) == 5
lib14_issn_digito.es_valido(378595, 5) == true
lib14_issn_digito.es_x(6) == true
```

Es decir: `0378595` se completa con `5` (ISSN `0378-5955`), y
`0000006` se completa con `X`.

## Origen y licencia

El algoritmo del dígito de control ISSN es el descrito en los
manuales oficiales de las agencias ISSN. Es un algoritmo público y
declarado: no se usa licencia de terceros ni se copió código ni texto
de ningún manual; la implementación es original, escrita para esta
ola de paquetes, y se ofrece bajo licencia MIT propia.

El compilador `blood` no está instalado en este entorno, así que el
paquete no se compiló ni se corrieron sus pruebas con la herramienta
oficial: queda [por verificar] con `blood test`. Los valores de los
`assert` del bloque `test "casos"` se verificaron en Python.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.

Fuente oficial del algoritmo: Centro Internacional del ISSN, «¿Qué es el número ISSN?» (octavo dígito, módulo 11, X si vale 10): https://www.issn.org/es/comprender-el-issn/que-es-el-numero-issn/ Algoritmo público; no se copió código ni texto; sin licencia de terceros que citar.
