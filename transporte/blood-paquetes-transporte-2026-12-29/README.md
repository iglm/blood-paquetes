# blood-paquetes — carril transporte y viajes, ola 5 (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de transporte y viajes de `iglm/blood-paquetes`: distancias, velocidad media, consumo de combustible, peajes, rutas, itinerarios, equipaje, pasaportes (estructura), visas (estructura), aeropuertos y códigos, vuelos y escalas, hoteles y reservas (estructura), buses, trenes, barcos, bicicletas, motos (mantenimiento), carros (mantenimiento), llantas y seguridad vial. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios, calendarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Estructura y flujo
Cada paquete vive en `transporte/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood` en sintaxis real de Blood 0.0.26 sin `println`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso y estado. Paquetes: `transporte_aeropuertos`, `transporte_barcos`, `transporte_bicicletas`, `transporte_buses`, `transporte_carros`, `transporte_consumo`, `transporte_distancias`, `transporte_equipaje`, `transporte_hoteles`, `transporte_itinerarios`, `transporte_llantas`, `transporte_motos`, `transporte_pasaportes`, `transporte_peajes`, `transporte_rutas`, `transporte_seguridad_vial`, `transporte_trenes`, `transporte_velocidad`, `transporte_visas`, `transporte_vuelos`. El código es original de la casa; el comportamiento de referencia y su licencia se declaran en cada README y en `LICENCIAS.md`, sin copiar código del origen.

## Uso
```sh
cd transporte/transporte_distancias
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0). Integración: Muse 1 copia `transporte/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde en la máquina de Muse 8 (detalle en `VERIFICACION.md`), 20 pruebas, 136 aserciones, 122 funciones públicas. Verificación en frío de cuenta distinta PASS; detalle en `VERIFICACION.md`. Frenos declarados: estructuras genéricas sin datos personales ni reservas reales; tarifas, límites, intervalos, fricción y tiempo de reacción entran como parámetros; seguridad vial es referencia educativa y no sustituye normas ni criterio de conducción; Blood 0.0.26 es prealfa sin compatibilidad antes de 1.0. Nada publicado.
