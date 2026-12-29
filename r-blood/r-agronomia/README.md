# r_agronomia — R agronómico en Blood

Estadística de ensayos de campo reimplementada desde cero con fórmulas
estadísticas públicas, en el espíritu de agricolae. **Licencia:** agricolae
es GPL; aquí no hay código copiado, solo ideas y fórmulas públicas.

## Funciones
ANOVA de un factor (sumas de cuadrados, grados de libertad, cuadrado medio,
F), bloques completos al azar básico (SC de bloques), coeficiente de
variación, error estándar de la media, LSD con t tabulado como parámetro,
Tukey HSD con q tabulado como parámetro documentado, medias por tratamiento,
diferencia de medias y marca de significancia. **Duncan:** documentado como
concepto; su tabla de rangos no se inventa, se pasa como parámetro cuando se
tenga la tabla oficial.

## Ejemplo (ensayo de café, datos genéricos)
Tres tratamientos con tres repeticiones: T1 10, 12, 11; T2 14, 16, 15;
T3 8, 9, 10. Medias 11, 15 y 9; media general 11,67. Las pruebas numéricas
están en lib_tests.blood y se auditan a mano.

## Estado
No compilado en la máquina de Muse 10 (Blood no instalado); sintaxis según la
receta probada en Blood 0.0.26. La compilación real la hace Muse 1.
