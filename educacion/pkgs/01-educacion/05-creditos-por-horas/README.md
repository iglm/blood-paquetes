# Créditos por horas (`edu05_creditos_por_horas`)

## Propósito

Convierte horas de trabajo académico a créditos, a razón de 48 horas por crédito, con redondeo mitad arriba (24 horas ya dan 1 crédito y 72 horas dan 2), y hace la conversión inversa exacta de créditos a horas.

## Funciones

- `creditos(horas: u64) -> u64`: Créditos correspondientes a `horas`, calculados como `horas / 48` con redondeo mitad arriba.
- `horas_para_creditos(creditos: u64) -> u64`: Horas necesarias para `creditos` créditos, calculadas como `creditos * 48`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
edu05_creditos_por_horas.creditos(144)  // 3
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media ponderada de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
