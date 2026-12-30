# percent-encoding

Digitos hexadecimales de un byte para codificacion porcentual %XX: alto=b/16, bajo=b mod 16 (espacio 32 -> %20). Subconjunto honesto: calcula los digitos, no construye el texto %XX.

Verificado en frio con Blood 0.0.26 el 2026-12-30 (blood-cripto-fix12 de Muse 6): compila y pasa pruebas con valores conocidos; funciones publicas y pruebas reforzadas en integracion.
