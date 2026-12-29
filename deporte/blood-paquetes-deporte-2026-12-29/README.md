# blood-paquetes — carril deporte, ola 6 (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de deporte de `iglm/blood-paquetes`: fútbol (reglas), posiciones, torneos (llaves), ligas (puntos), ciclismo, atletismo (marcas), natación, patinaje de velocidad, entrenamiento (series), calentamiento, estiramiento deportivo, nutrición deportiva (estructura), hidratación deportiva, lesiones (prevención, estructura), arbitraje, estadísticas deportivas, récords (estructura), olimpiadas (estructura), deportes extremos (seguridad) y e-sports (torneos). Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Estructura y flujo
Cada paquete vive en `deporte/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood` en sintaxis real de Blood 0.0.26 sin `println`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso y estado. Paquetes: `deporte_arbitraje`, `deporte_atletismo`, `deporte_calentamiento`, `deporte_ciclismo`, `deporte_entrenamiento`, `deporte_esports`, `deporte_estadisticas`, `deporte_estiramiento`, `deporte_extremos`, `deporte_futbol_reglas`, `deporte_hidratacion`, `deporte_lesiones`, `deporte_ligas`, `deporte_natacion`, `deporte_nutricion`, `deporte_olimpiadas`, `deporte_patinaje`, `deporte_posiciones`, `deporte_records`, `deporte_torneos`. El código es original de la casa; el comportamiento de referencia y su licencia se declaran en cada README y en `LICENCIAS.md`, sin copiar código del origen.

## Uso
```sh
cd deporte/deporte_ligas
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0). Integración: Muse 1 copia `deporte/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde en la máquina de Muse 8 (detalle en `VERIFICACION.md`), 20 pruebas, 240 aserciones, 120 funciones públicas. Verificación en frío de cuenta distinta PASS; detalle en `VERIFICACION.md`. Frenos declarados: estructuras genéricas sin datos personales; sin consejo médico ni nutricional individual, hidratación, nutrición y prevención de lesiones son referencia educativa con parámetros; pesos disciplinarios y de medallero, marcas de clasificación, límites de seguridad y proporciones entran como parámetros, sin reglamentos congelados; Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado.
