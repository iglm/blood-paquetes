# blood-paquetes — carril salud y cuerpo, ola 4 (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de salud y cuerpo de `iglm/blood-paquetes`: índice de masa corporal, metabolismo basal, calorías, macronutrientes, hidratación, sueño y ciclos, frecuencia cardíaca y zonas, presión arterial, glucosa, colesterol, vitaminas, minerales, vacunas (estructura de calendario), primeros auxilios (pasos y tiempos), signos vitales, postura, ejercicio y series, estiramientos, salud mental y hábitos, y ergonomía. Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud. Los rangos con fuente oficial (OMS, AHA/ACC, ADA, Departamento de Salud Pública de Illinois) se citan en cada README y en `LICENCIAS.md`; lo demás entra como parámetro o aproximación educativa declarada.

## Estructura y flujo
Cada paquete vive en `salud/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood` en sintaxis real de Blood 0.0.26 sin `println`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso, estado y la declaración de que no es consejo médico. Paquetes: `salud_calorias`, `salud_colesterol`, `salud_ejercicio`, `salud_ergonomia`, `salud_estiramientos`, `salud_frecuencia_cardiaca`, `salud_glucosa`, `salud_hidratacion`, `salud_imc`, `salud_macronutrientes`, `salud_mental_habitos`, `salud_metabolismo`, `salud_minerales`, `salud_postura`, `salud_presion_arterial`, `salud_primeros_auxilios`, `salud_signos_vitales`, `salud_sueno`, `salud_vacunas`, `salud_vitaminas`. El código es original de la casa; el comportamiento de referencia y su licencia se declaran en cada README y en `LICENCIAS.md`, sin copiar código del origen.

## Uso
```sh
cd salud/salud_imc
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0). Integración: Muse 1 copia `salud/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde en la máquina de Muse 8 (detalle en `VERIFICACION.md`), 20 pruebas, 147 aserciones, 120 funciones públicas. Verificación en frío de cuenta distinta PASS; pendiente solo la integración de Muse 1. Frenos declarados: referencia educativa general, sin diagnóstico ni recomendación individual; estimaciones poblacionales (metabolismo, frecuencia máxima, 1RM) y aproximaciones (7700 kcal/kg, ciclo de sueño de 90 minutos, factor sodio-sal 2,5) declaradas en su paquete; vitaminas, minerales y vacunas no congelan tablas ni calendarios, entran como parámetros; Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado.
