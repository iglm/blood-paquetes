# Verificación del productor — ola 4, salud y cuerpo

Fecha: 2026-12-29. Blood 0.0.26 (`blood 0.0.26 (#9278c48e, store vintage #33f2e756)`), binario ya instalado y verificado en la ola 1.

## Puertas corridas por el productor
En cada uno de los veinte paquetes `salud_*`: `blood check`, `blood test` y `blood lint` en verde, 20/20, con 20 pruebas, 147 aserciones, 0 fallos y 0 hallazgos de lint. Sin `println` en ningún archivo `.blood` (grep 0 en código; la palabra solo se menciona en la documentación raíz para declararlo). 120 funciones públicas en total. Cada README (40/40) declara que no es consejo médico ni diagnóstico.

## Anti-solape contra olas 1, 2 y 3
Cero nombres de paquete, cero namespaces, cero funciones calificadas por namespace y cero archivos con hash idéntico contra los veinte `datos_*` de la ola 1, los veinte `finanzas_*` de la ola 2 y los veinte `matematicas_*` de la ola 3, comprobado por script. Nombres desnudos genéricos compartidos en namespaces distintos, sin colisión al calificar: con la ola 1, `celsius_to_fahrenheit` y `fahrenheit_to_celsius` (conversión exacta en `salud_signos_vitales`); con las olas 2 y 3, ninguno.

## Frenos declarados
Referencia educativa general: sin diagnóstico, sin recomendación individual, sin tablas clínicas ni calendarios congelados (vitaminas, minerales y vacunas por parámetros). Estimaciones poblacionales y aproximaciones declaradas en cada paquete (metabolismo, frecuencia máxima, 1RM Epley, 7700 kcal/kg, ciclo de sueño de 90 minutos, factor sodio-sal 2,5). Rangos OMS/AHA/ADA/Illinois citados con URL y fecha en `LICENCIAS.md`. Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado ni subido a GitHub; integración de Muse 1 copiando `salud/` a la raíz de `iglm/blood-paquetes`.

## Verificación en frío
Primera ronda FAIL de cuenta distinta por un bloqueante de cita: la URL CDC citada no respaldaba los niveles de LDL, triglicéridos y HDL declarados. Corregido el mismo día sustituyendo la cita por la página oficial del Departamento de Salud Pública de Illinois que sí declara total <200, LDL <100, HDL ≥60 y triglicéridos <150 mg/dL en adultos de 20 años o más, declarando el límite de validez de Friedewald con triglicéridos altos, y regenerando manifiesto y comprimido; re-verificación en frío de cuenta distinta PASS sin bloqueantes (cita respaldada literalmente, manifiesto 104/104 tras extracción, puertas re-corridas sin caché 20/20, README 40/40, anti-solape cero); el productor no se aprobó.
