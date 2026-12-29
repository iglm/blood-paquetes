# Diferencia de husos horarios (`geo13_diferencia_husos`)

## Propósito

Compara husos horarios y convierte una hora UTC a hora local. Como `u64` no admite signo, cada huso se codifica como 720 más su desplazamiento en minutos respecto a UTC: UTC-12 es 0, UTC es 720, UTC-5 es 420 y UTC+14 es 1560. La diferencia entre husos se devuelve en minutos y en horas multiplicadas por 100. La hora local se expresa en minutos desde la medianoche local (0 a 1439), con el módulo 1440 aplicado sobre una suma siempre positiva para no restar por debajo de cero.

## Funciones

- `diferencia_minutos(huso_a: u64, huso_b: u64) -> u64`: Diferencia absoluta entre dos husos codificados, en minutos.
- `diferencia_horas_x100(huso_a: u64, huso_b: u64) -> u64`: La misma diferencia en horas multiplicadas por 100, con redondeo mitad arriba.
- `hora_local_minutos(hora_utc_minutos: u64, huso: u64) -> u64`: Minutos desde la medianoche local para una hora UTC en minutos (0 a 1439) y un huso codificado.
- `es_mismo_huso(huso_a: u64, huso_b: u64) -> bool`: Devuelve `true` cuando ambos husos codificados coinciden.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
geo13_diferencia_husos.diferencia_minutos(720, 1020)  // 300
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de desplazamiento horario de `datetime.timezone` y de aritmética modular de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Husos codificados entre 0 (UTC-12) y 1560 (UTC+14) y horas UTC entre 0 y 1439 minutos, es decir, valores moderados de ese orden. Fuera de ese rango el resultado ya no representa un huso real y, con valores extremos cercanos al límite de `u64`, la aritmética puede desbordar: la suma `hora_utc_minutos + huso + 720` de la hora local y la multiplicación por 100 de la diferencia en horas (con su duplicación interna al redondear) no están guardadas contra desbordamiento. La resta de la diferencia absoluta y la división del redondeo sí están guardadas contra resta bajo cero y división por cero, pero eso no hace seguros los valores extremos.
