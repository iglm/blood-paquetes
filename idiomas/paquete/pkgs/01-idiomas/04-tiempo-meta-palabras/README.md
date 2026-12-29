# Tiempo para una meta de palabras (`idi04_tiempo_meta_palabras`)

## Propósito

Calcula cuántos días lleva alcanzar una meta de palabras nuevas a un ritmo diario dado, qué ritmo diario hace falta para cumplir la meta en un plazo y cuántas palabras se juntan en una cantidad de días. Los días y el ritmo necesario redondean hacia arriba, porque un día o una palabra de menos dejaría la meta sin cumplir. Un ritmo o un plazo en cero, o cualquier entrada fuera del dominio seguro, devuelve 0; ese 0 también es el resultado legítimo cuando la meta es de cero palabras o el ritmo es cero al contar palabras en días.

## Funciones

- `dias_para_meta(palabras_meta: u64, palabras_por_dia: u64) -> u64`: Días necesarios para la meta a ese ritmo, redondeado hacia arriba; 0 fuera del dominio seguro.
- `palabras_por_dia_para_plazo(palabras_meta: u64, dias: u64) -> u64`: Ritmo diario necesario para cumplir la meta en el plazo, redondeado hacia arriba; 0 fuera del dominio seguro.
- `palabras_en_dias(palabras_por_dia: u64, dias: u64) -> u64`: Palabras que se juntan a ese ritmo en esos días; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi04_tiempo_meta_palabras.dias_para_meta(1000, 20)  // 50
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Meta de 0 a 1000000 palabras, ritmo de 1 a 10000 palabras por día para calcular los días y de 0 a 10000 para contar palabras en días, y plazo de 1 a 3650 días para calcular el ritmo y de 0 a 3650 para contar palabras en días. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 10000 por 3650.
