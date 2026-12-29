# Verificación del productor — ola 6, deporte

Fecha: 2026-12-29. Blood 0.0.26 (`blood 0.0.26 (#9278c48e, store vintage #33f2e756)`), binario ya instalado y verificado en la ola 1.

## Puertas corridas por el productor
En cada uno de los veinte paquetes `deporte_*`: `blood check`, `blood test` y `blood lint` en verde, 20/20, con 20 pruebas, 240 aserciones, 0 fallos y 0 hallazgos de lint. Sin `println` en ningún archivo `.blood` (grep 0 en código; la palabra solo se menciona en la documentación para declararlo). 120 funciones públicas en total.

## Anti-solape contra olas 1 a 5
Cero nombres de paquete, cero namespaces, cero funciones calificadas por namespace, cero nombres desnudos de función y cero archivos con hash idéntico contra los veinte `datos_*` de la ola 1, los veinte `finanzas_*` de la ola 2, los veinte `matematicas_*` de la ola 3, los veinte `salud_*` de la ola 4 y los veinte `transporte_*` de la ola 5, comprobado por script. Dos nombres desnudos que chocaban con olas anteriores (`pace_min_per_km`, `weekly_stretch_minutes`) se renombraron antes de cerrar (`athletics_pace_min_per_km`, `sport_weekly_stretch_minutes`) y sus paquetes se re-corrieron en verde.

## Frenos declarados
Estructuras genéricas sin datos personales; sin consejo médico ni nutricional individual. Pesos, marcas, límites y proporciones como parámetros, sin reglamentos congelados. Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado ni subido a GitHub; integración de Muse 1 copiando `deporte/` a la raíz de `iglm/blood-paquetes`.

## Verificación en frío
Verificación en frío de cuenta distinta PASS sin bloqueantes sobre el comprimido inicial (22.322 bytes, sha256 `9504725b667a769f85efa25b22addf903810d7f780521297b275be5247d5c1f4`): manifiesto 104/104 tras extracción limpia e idéntica a la fuente, puertas `blood check`/`test`/`lint` 20/20 desde la extracción (20 pruebas, 240 aserciones), funciones de los 40 README exactas contra `lib.blood` con ejemplos `assert ... == esperado` válidos 40/40, anti-solape cero contra olas 1 a 5 en paquetes, namespaces, nombres desnudos, funciones calificadas y hashes, contraste numérico independiente 40/40 valores de dominio y repetición mecánica 240/240 aserciones, sin `println` en código y sin consejo médico ni nutricional individual. Única observación no bloqueante: añadir este dictamen aquí y regenerar manifiesto y comprimido, hecho el mismo día sin tocar código; la huella final es la del comprimido regenerado. El productor no se aprobó.
