# red_base64 — Base64

## Propósito
Codificación Base64 (RFC 4648): longitud codificada, relleno, grupos y sobrecarga. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `b64_encoded_len(bytes)` — ⌈n/3⌉·4 caracteres
- `b64_padding_count(bytes)` — (3 − n mod 3) mod 3 signos =
- `b64_decoded_max_len(chars)` — ⌊c/4⌋·3 bytes máximos
- `b64_overhead_percent(bytes)` — 100·(codificado − n)/n %
- `b64_data_chars(bytes)` — codificado − relleno

- `codificar(s)` — Base64 real sobre texto: `codificar("cafe")` = `Y2FmZQ==` (completado en casa 2026-12-30)
- `decodificar(s)` — inverso real, error ante símbolo inválido

## Ejemplo
`red_base64.b64_encoded_len(3.0)` = 4, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
