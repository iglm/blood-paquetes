# Nivel CEFR por puntaje (`idi01_nivel_cefr_por_puntaje`)

## Propósito

Convierte un puntaje de examen de 0 a 100 en un nivel de 1 a 6, en el espíritu de la escala CEFR (1 = A1, 2 = A2, 3 = B1, 4 = B2, 5 = C1, 6 = C2), con umbrales declarados por este paquete: el nivel 1 va de 0 a 39, el 2 de 40 a 54, el 3 de 55 a 69, el 4 de 70 a 84, el 5 de 85 a 94 y el 6 de 95 a 100. También da el puntaje mínimo de cada nivel y cuántos puntos faltan para el siguiente. Un puntaje mayor que 100 o un nivel fuera de 1 a 6 devuelve 0; ese 0 también es el puntaje mínimo legítimo del nivel 1 y los puntos que faltan cuando ya se está en el nivel 6.

## Funciones

- `nivel_cefr(puntaje: u64) -> u64`: Nivel de 1 a 6 según los umbrales declarados; 0 si el puntaje supera 100.
- `puntaje_minimo_nivel(nivel: u64) -> u64`: Puntaje mínimo del nivel (0, 40, 55, 70, 85 o 95); 0 si el nivel está fuera de 1 a 6.
- `puntos_para_siguiente_nivel(puntaje: u64) -> u64`: Puntos que faltan para alcanzar el umbral del nivel siguiente; 0 en el nivel 6 o si el puntaje supera 100.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi01_nivel_cefr_por_puntaje.nivel_cefr(70)  // 4
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Puntaje de 0 a 100 y nivel de 1 a 6. Fuera de ese dominio las funciones devuelven 0 sin restar ni dividir, así que no hay división por cero ni desbordamiento: no se hace ninguna multiplicación y las restas solo ocurren cuando el puntaje está por debajo del umbral correspondiente.
