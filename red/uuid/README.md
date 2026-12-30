# red_uuid — UUID

## Propósito
UUID (RFC 9562): entropía v4, colisión por cumpleaños y sobrecarga textual. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `uuid_v4_entropy_bits()` — 122 bits aleatorios en v4
- `uuid_collision_probability(count)` — 1 − exp(−n(n−1)/(2·2^122))
- `uuid_text_overhead_percent()` — 100·(36 − 16)/16 % texto frente a binario
- `uuid_hex_digits()` — 32 dígitos hexadecimales
- `uuid_expected_collisions(count)` — n²/(2·2^122)

- `es_valido(s)` — formato 8-4-4-4-12 hexadecimal real sobre texto (completado en casa 2026-12-30)
- `version(s)` / `variante_rfc(s)` — dígito de versión y variante RFC
- `formatear(hex32)` — inserta guiones; no genera UUID (exige aleatoriedad del anfitrión)

## Ejemplo
`red_uuid.uuid_v4_entropy_bits()` = 122, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
