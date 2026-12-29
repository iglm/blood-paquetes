# Verificación del productor — ola 5, transporte y viajes

Fecha: 2026-12-29. Blood 0.0.26 (`blood 0.0.26 (#9278c48e, store vintage #33f2e756)`), binario ya instalado y verificado en la ola 1.

## Puertas corridas por el productor
En cada uno de los veinte paquetes `transporte_*`: `blood check`, `blood test` y `blood lint` en verde, 20/20, con 20 pruebas, 136 aserciones, 0 fallos y 0 hallazgos de lint. Sin `println` en ningún archivo `.blood` (grep 0 en código; la palabra solo se menciona en la documentación para declararlo). 122 funciones públicas en total.

## Anti-solape contra olas 1, 2, 3 y 4
Cero nombres de paquete, cero namespaces, cero funciones calificadas por namespace, cero nombres desnudos de función y cero archivos con hash idéntico contra los veinte `datos_*` de la ola 1, los veinte `finanzas_*` de la ola 2, los veinte `matematicas_*` de la ola 3 y los veinte `salud_*` de la ola 4, comprobado por script.

## Frenos declarados
Estructuras genéricas sin datos personales ni reservas reales; tarifas, límites, intervalos, fricción, tiempo de reacción y factor de emisiones como parámetros, sin normas de país congeladas. Seguridad vial como referencia educativa. Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado ni subido a GitHub; integración de Muse 1 copiando `transporte/` a la raíz de `iglm/blood-paquetes`.

## Verificación en frío
Primera ronda FAIL condicionado de cuenta distinta por un bloqueante documental: los ejemplos de 38 de los 40 README eran `assert` sin comparación sobre `f64`, Blood inválido reproducido por el verificador. Corregido el mismo día añadiendo `== <esperado>` exacto en los 38, sin tocar código, y regenerando manifiesto y comprimido; lo demás PASS completo en esa ronda (manifiesto 104/104 tras extracción, puertas 20/20, funciones 40/40 exactas, anti-solape cero, contraste numérico independiente 136/136). Re-verificación en frío de cuenta distinta PASS sin bloqueantes sobre el comprimido regenerado (ejemplos README 40/40 válidos y ejecutados 20/20, manifiesto 104/104 tras extracción, puertas 20/20, código .blood intacto); el productor no se aprobó.
