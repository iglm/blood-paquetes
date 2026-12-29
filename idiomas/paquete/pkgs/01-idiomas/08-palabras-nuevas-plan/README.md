# Plan de palabras nuevas (`idi08_palabras_nuevas_plan`)

## Propósito

Planifica el aprendizaje de vocabulario nuevo: total de palabras según los días y el ritmo diario, días necesarios para alcanzar una meta a ese ritmo, y ritmo diario necesario para alcanzarla en unos días dados. Los días y el ritmo para una meta redondean hacia arriba, porque un día empezado y una palabra empezada cuentan enteros. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo con cero días, cero ritmo o meta cero.

## Funciones

- `total_palabras_nuevas(dias: u64, palabras_por_dia: u64) -> u64`: Total del plan, `dias * palabras_por_dia`; 0 fuera del dominio seguro.
- `dias_para_meta(meta_palabras: u64, palabras_por_dia: u64) -> u64`: Días para la meta al ritmo dado, redondeados hacia arriba; 0 fuera del dominio seguro o con ritmo cero.
- `palabras_por_dia_para_meta(meta_palabras: u64, dias: u64) -> u64`: Ritmo diario para la meta en esos días, redondeado hacia arriba; 0 fuera del dominio seguro o con cero días.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi08_palabras_nuevas_plan.total_palabras_nuevas(30, 10)  // 300
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 3650 días, de 0 a 500 palabras por día y meta de 0 a 100000 palabras. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 3650 por 500 y la suma mayor es 100000 más 3649.
