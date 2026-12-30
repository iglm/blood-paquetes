# crc8

CRC-8 real con polinomio 0x07, inicial 0, sin reflexion ni xor final,
paso bit a bit: el chequeo clasico de `"123456789"` da 244 (0xF4).
Reemplaza la entrega crc-conceptual de Muse 6, cuyo paso se reducia a
xor truncado sin polinomio; la casa completo el algoritmo el
2026-12-30. Verificado en frio con Blood 0.0.26.
