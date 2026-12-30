# red_hexadecimal — Hexadecimal

## Propósito
Hexadecimal: longitud, bytes, bits y valor máximo. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `hex_len(bytes)` — 2 caracteres por byte
- `hex_decoded_bytes(chars)` — ⌊caracteres/2⌋ bytes
- `hex_chars_for_bits(bits)` — ⌈bits/4⌉ caracteres
- `hex_max_value(chars)` — 16^caracteres − 1
- `hex_overhead_percent(bytes)` — 100·(2n − n)/n %

- `codificar(s)` — hexadecimal real sobre texto: `codificar("cafe")` = `63616665` (completado en casa 2026-12-30)
- `decodificar(s)` — inverso real, error ante longitud impar o símbolo inválido

## Ejemplo
`red_hexadecimal.hex_len(16.0)` = 32, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
