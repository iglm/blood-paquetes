# r_emmeans — medias marginales en Blood

Medias marginales estimadas para ensayos de campo, reimplementadas desde
cero con fórmulas públicas. **Licencia:** emmeans y agricolae son GPL; cero
código copiado.

14 funciones reales: media por tratamiento, medias marginales ajustadas por
2 y 3 bloques, error estándar de la media, diferencia entre medias, error
estándar de la diferencia, intervalo inferior y superior con t tabulado
como parámetro documentado, contraste lineal simple, error estándar del
contraste, estadístico t, agrupación por letras con LSD como parámetro,
media general y efecto de tratamiento.

Valores conocidos calculados a mano (ensayo de café genérico, 3
tratamientos y 3 bloques): marginales T1 11, T2 15, T3 9; media general
11,67; diferencia T2-T1 4; contraste T2 contra promedio de T1 y T3 igual a
5; con MSE 0,6667 y n 3 el error estándar es 0,4714.

Estado: compilado y verificado en frío con Blood 0.0.26 el 2026-12-30
(blood test: 1 prueba, 17 aserciones contra valores calculados a mano,
las 14 funciones cubiertas). Correcciones mecánicas al integrar: formato
de package.blood de la casa, raiz() reemplazada por std.f64.sqrt,
funciones públicas y nombres de prueba entre comillas.
