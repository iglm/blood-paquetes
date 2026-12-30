# adler-suma

Componentes Adler-32 sobre suma agregada: a=(1+suma) mod 65521, b=(b+a) mod 65521, valor=b*65536+a. Subconjunto honesto: no recorre bytes; quien llama agrega la suma y acumula b por paso.

Verificado en frio con Blood 0.0.26 el 2026-12-30 (blood-cripto-fix12 de Muse 6): compila y pasa pruebas con valores conocidos; funciones publicas y pruebas reforzadas en integracion.
