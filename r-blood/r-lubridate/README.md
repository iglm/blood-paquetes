# r_lubridate — fechas en Blood

Reglas públicas de calendario reimplementadas desde cero. **Licencia:**
lubridate es GPL; cero código copiado. Fechas como días desde 1970-01-01.

16 funciones reales: es bisiesto, días del año, días del mes, días entre
fechas, sumar días, fecha de cosecha, día de semana, diferencia en meses,
sumar meses como total de meses, año y mes desde total de meses, día del
año, trimestre, semestre, días restantes del año y semanas entre fechas.
Año, mes y día desde días absolutos quedan documentados como concepto en
esta pasada porque exigen el algoritmo civil completo con división entera
verificada; no se fingen con una fórmula afín.

Valores conocidos a mano: 2024 es bisiesto y febrero tiene 29 días; 2025
no; 1970-01-01 fue jueves, día de semana 4 con domingo 0; el 1 de marzo
de 2025 es el día 60 del año; floración más 210 días da la fecha de
cosecha de café del ejemplo genérico.

Estado: verificado en frío el 2026-12-30 con Blood 0.0.26, 27 pruebas
pasadas de 27 cubriendo las 16 funciones. Correcciones mecánicas declaradas:
funciones públicas y piso entero en año desde total de meses y trimestre.
