# blood-paquetes — carril matemáticas y estadística avanzada, ola 3 (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de matemáticas y estadística avanzada de `iglm/blood-paquetes`: fracciones, decimales periódicos, porcentajes compuestos, regla de tres, proporcionalidad, ecuaciones lineales, cuadráticas, sistemas 2x2, funciones, pendiente, áreas, perímetros, volúmenes, Pitágoras, trigonometría básica, probabilidad, combinaciones, permutaciones, distribuciones, y regresión y correlación avanzadas. Los temas regresión lineal y correlación de esta ola viven fusionados y declarados en `matematicas_regresion_avanzada` (ponderados, por el origen, errores estándar, R cuadrado ajustado, t de la correlación, Durbin-Watson), versión distinta de `datos_regresion` y `datos_correlacion` de la ola 1, para cerrar el carril en veinte paquetes sin duplicar.

## Estructura y flujo
Cada paquete vive en `matematicas/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood` en sintaxis real de Blood 0.0.26 sin `println`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso y estado. Paquetes: `matematicas_fracciones`, `matematicas_decimales`, `matematicas_porcentajes`, `matematicas_regla_tres`, `matematicas_proporcionalidad`, `matematicas_ecuaciones_lineales`, `matematicas_cuadraticas`, `matematicas_sistemas`, `matematicas_funciones`, `matematicas_pendiente`, `matematicas_areas`, `matematicas_perimetros`, `matematicas_volumenes`, `matematicas_pitagoras`, `matematicas_trigonometria`, `matematicas_probabilidad`, `matematicas_combinaciones`, `matematicas_permutaciones`, `matematicas_distribuciones`, `matematicas_regresion_avanzada`. El código es original de la casa; el comportamiento de referencia y su licencia se declaran en cada README y en `LICENCIAS.md`, sin copiar código del origen.

## Uso
```sh
cd matematicas/matematicas_fracciones
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0). Integración: Muse 1 copia `matematicas/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde en la máquina de Muse 8 (detalle en `VERIFICACION.md`). Verificación en frío de cuenta distinta PASS; pendiente solo la integración de Muse 1. Frenos declarados: la acumulada normal y el perímetro de elipse son aproximaciones declaradas en su código y README, no formas cerradas exactas; factorial y combinaciones enteras llevan guarda de desbordamiento de `u64`; Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado.
