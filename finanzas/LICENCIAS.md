# Licencias y normas verificadas del origen — carril finanzas y comercio (ola 2)

Fecha de verificación: 2026-12-29. Ningún paquete copia código del origen: todo el código Blood es original de la casa y va bajo la licencia MIT del repositorio `iglm/blood-paquetes` (Copyright 2026 Lucas Mateo Tabares Franco, leída en el repositorio el 2026-12-29 en la ola 1). Lo que se toma del origen es la fórmula estándar y, donde aplica, la norma colombiana citada.

- **Blood (`iglm/blood`, fork de `anomalyco/blood`):** licencia MIT, Copyright 2026 Anomaly, leída en el `LICENSE` del repositorio el 2026-12-29 (ola 1). Probado con Blood 0.0.26.
- **IVA Colombia:** tarifa general del 19 % según el artículo 468 del Estatuto Tributario; verificado el 2026-12-29 contra el Concepto DIAN que declara su vigencia desde el 1 de enero de 2017 (Ley 1819 de 2016). El paquete no decide si un bien es gravado (19 % o 5 %), exento o excluido: la tarifa entra como parámetro y `general_rate()` solo devuelve la general citada.
- **Prestaciones sociales Colombia:** cesantías un mes de salario por año proporcional (CST art. 249, fórmula base × días/360), intereses de cesantías del 12 % anual proporcional (Ley 52 de 1975), prima de servicios 30 días por año proporcional (CST art. 306, base × días/360) y vacaciones 15 días hábiles por año, compensación salario × días/720 (CST art. 186). Verificado el 2026-12-29 contra resúmenes que citan esas normas; la base (con auxilio de transporte cuando aplica) la compone quien llama. No es asesoría laboral.
- **Retenciones, nómina, divisas:** sin tarifas congeladas. Las tarifas de retención en la fuente, salud y pensión y las tasas de cambio cambian por norma o mercado y entran como parámetros de quien llama, que debe tomarlas de la tabla DIAN o la norma vigente del concepto.
- **Fórmulas financieras estándar** (interés, cuota francesa, amortización alemana, EOQ, punto de equilibrio, VPN, margen/recargo, churn, razones de balance): matemática pública sin origen con licencia; valores de prueba calculados de forma independiente.

Nada GPL/AGPL entró ni como código ni como copia.
