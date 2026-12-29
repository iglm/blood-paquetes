# r_agricolae — agricolae en Blood

Estadística de ensayos de campo reimplementada desde cero con fórmulas
públicas. **Licencia:** agricolae es GPL; cero código copiado, solo ideas y
fórmulas públicas.

Funciones: diseño completamente al azar, bloques completos al azar (ANOVA de
dos factores sin interacción), cuadrado latino básico, LSD, Tukey HSD,
Duncan con rangos críticos como parámetros documentados, coeficiente de
variación, error estándar, medias, AUDPC por trapecio, incidencia, severidad
e índice de enfermedad. **SNK:** documentado como concepto sin inventar su
tabla; se implementa cuando se pase la tabla oficial como parámetro.

Ejemplo de ensayo de café con datos genéricos y cálculo a mano en
lib_tests.blood: SC total 60, SC tratamiento 56, SC error 4, F 42.

Estado: no compilado en la máquina de Muse 10; Muse 1 compila en frío con
blood test en Blood 0.0.26.
