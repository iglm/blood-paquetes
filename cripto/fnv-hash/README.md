# fnv-hash

Paso FNV-1a de 32 bits: hash=((hash xor byte)*16777619) mod 2^32, desde la base 2166136261. Verificado: FNV-1a('a')=3826002220.

Verificado en frio con Blood 0.0.26 el 2026-12-30 (blood-cripto-fix12 de Muse 6): compila y pasa pruebas con valores conocidos; funciones publicas y pruebas reforzadas en integracion.
