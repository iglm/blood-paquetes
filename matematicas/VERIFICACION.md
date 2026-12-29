# Verificación del productor — ola 3, matemáticas y estadística avanzada

Fecha: 2026-12-29. Blood 0.0.26 (`blood 0.0.26 (#9278c48e, store vintage #33f2e756)`), binario ya instalado y verificado en la ola 1.

## Puertas corridas por el productor
En cada uno de los veinte paquetes `matematicas_*`: `blood check`, `blood test` y `blood lint` en verde, 20/20, con 20 pruebas, 160 aserciones, 0 fallos y 0 hallazgos de lint. Sin `println` en ningún archivo `.blood` (grep 0 en código; la palabra solo se menciona en la documentación raíz para declararlo). 127 funciones públicas en total.

## Anti-solape contra olas 1 y 2
Cero nombres de paquete, cero namespaces, cero funciones calificadas por namespace y cero archivos con hash idéntico contra los veinte `datos_*` de la ola 1 y los veinte `finanzas_*` de la ola 2, comprobado por script. Nombres desnudos genéricos compartidos en namespaces distintos, sin colisión al calificar: con la ola 1, `add`, `multiply`, `scale`, `subtract`, `union`; con la ola 2, `round_to`. Regresión y correlación de esta ola viven fusionadas en `matematicas_regresion_avanzada` con funciones que la ola 1 no tiene (ponderados, por el origen, errores estándar, R cuadrado ajustado, t de la correlación, Durbin-Watson, residuo máximo); no duplica `datos_regresion` (fit/predict/MSE) ni `datos_correlacion` (covarianza/Pearson/Spearman).

## Frenos declarados
La acumulada normal (Abramowitz y Stegun) y el perímetro de elipse (Ramanujan) son aproximaciones declaradas en código y README. Factorial entero con guarda n ≤ 20 y permutaciones con repetición con guarda de desbordamiento de `u64`. Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado ni subido a GitHub; integración de Muse 1 copiando `matematicas/` a la raíz de `iglm/blood-paquetes`.

## Verificación en frío
PASS sin bloqueantes de cuenta distinta (manifiesto 104/104 tras extracción, puertas re-corridas sin caché de veredicto 20/20, README 40/40 exactos, anti-solape cero, contraste numérico independiente 49/49). Sus dos observaciones documentales y la aserción faltante de `intercept_std_error` se corrigieron el mismo día y el manifiesto y el comprimido se regeneraron; el productor no se aprobó.
