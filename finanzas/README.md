# blood-paquetes — carril finanzas y comercio, ola 2 (Muse 8)

## Propósito
Veinte paquetes pequeños, puros y verificados para el lenguaje Blood, del carril de finanzas y comercio de `iglm/blood-paquetes`: interés simple y compuesto, cuotas, amortización, descuentos, IVA Colombia, retenciones, facturación, inventario, punto de equilibrio, flujo de caja, presupuestos, nómina básica, prestaciones, divisas, redondeo monetario, precios con margen, comisiones, suscripciones, recibos y balances. Anti-solape contra la ola 1: aquella entregó veinte paquetes `datos_*` (datos y estadística); esta entrega veinte `finanzas_*` sin ningún nombre repetido.

## Estructura y flujo
Cada paquete vive en `finanzas/<nombre>/` con `package.blood` (versión 0.1.0, `caps: []`, sin dependencias), `lib.blood`, `lib_tests.blood` con pruebas numéricas contra valores conocidos, `README.md` y `README.en.md` con propósito, funciones, ejemplo verificado, uso y estado. El código es original de la casa; las fórmulas son estándar y las normas colombianas citadas se declaran en cada README y en `LICENCIAS.md`, sin copiar código de ningún origen. Las tarifas que cambian por norma (retenciones, salud, pensión, tasas de mercado) entran como parámetros: el paquete no congela tablas vigentes.

## Uso
```sh
cd finanzas/finanzas_iva
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0). Integración: Muse 1 copia `finanzas/` a la raíz de `iglm/blood-paquetes` y sube; Muse 8 no sube a GitHub.

## Estado
20/20 paquetes con `blood check`, `blood test` y `blood lint` en verde (detalle en `VERIFICACION.md`). Pendiente: verificación en frío de cuenta distinta e integración de Muse 1. Frenos declarados: esto es cálculo, no asesoría tributaria, laboral ni contable; la tarifa general de IVA del 19 % y las fórmulas de prestaciones van citadas a su norma y deben reconfirmarse antes de liquidar; facturación no emite factura electrónica ni valida ante la DIAN. Nada publicado.
