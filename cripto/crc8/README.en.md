# crc8

Real CRC-8 with polynomial 0x07, init 0, no reflection or final xor,
bit-by-bit step: the classic check of `"123456789"` gives 244 (0xF4).
Replaces Muse 6's crc-conceptual delivery, whose step reduced to
truncated xor with no polynomial; the house completed the algorithm
on 2026-12-30. Cold-verified with Blood 0.0.26.
