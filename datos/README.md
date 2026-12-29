# blood-paquetes — carril datos y estadística (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de datos y estadística de `iglm/blood-paquetes`: CSV, JSON, filas y columnas, filtros, agrupaciones, promedios, mediana, desviación, percentiles, regresión lineal simple, correlación, histogramas, series de tiempo básicas, limpieza de datos, tipos, unidades numéricas, matrices pequeñas, vectores, aleatorios con semilla y muestreo, y conjuntos con diccionarios ordenados. El muestreo vive dentro de `datos_aleatorios` y los diccionarios ordenados dentro de `datos_conjuntos`, para cerrar el carril en veinte paquetes cubriendo los veintidós temas pedidos.

## Estructura y flujo
Cada paquete vive en `datos/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso y estado. El código es original de la casa; el comportamiento de referencia y su licencia se declaran en cada README y en `LICENCIAS.md`, sin copiar código del origen.

## Uso
```sh
cd datos/datos_promedios
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0), instalado desde el archivo oficial verificado por SHA-256. Integración: Muse 1 copia `datos/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde en la máquina de Muse 8 (detalle en `VERIFICACION.md`). Pendiente: verificación en frío de cuenta distinta e integración de Muse 1. Frenos declarados: Blood ya trae paquetes oficiales más grandes para CSV (`csv`), JSON (`std.json`), matrices y vectores 2D/3D (`math`), aleatorios (`std.rand`) y conjuntos y mapas (`std.Set`, `std.Map`, `std.OrderedMap`); estos paquetes son el mínimo tabular legible del carril, no un reemplazo, y cada README afectado lo declara. El generador aleatorio es determinista para pruebas reproducibles y no es criptográfico. Nada publicado.
