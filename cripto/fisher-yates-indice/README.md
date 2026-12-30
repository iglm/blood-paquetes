# fisher-yates-indice

Indice Fisher-Yates: j=piso(i*azar) con azar en [0,1) e i posiciones restantes; j queda en [0,i-1]. Subconjunto honesto: calcula el indice, no baraja el vector.

Verificado en frio con Blood 0.0.26 el 2026-12-30 (blood-cripto-fix12 de Muse 6): compila y pasa pruebas con valores conocidos; funciones publicas y pruebas reforzadas en integracion.
