# finanzas_prestaciones — Prestaciones sociales Colombia

## Propósito
Cesantías (base × días/360), intereses de cesantías al 12 % anual proporcional, prima de servicios y vacaciones (salario × días/720), según fórmulas del CST. La base incluye auxilio de transporte cuando aplica; quien llama la compone. No es asesoría laboral. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `severance(base: f64, days: f64) -> f64`
- `severance_interest(severance_value: f64, days: f64) -> f64`
- `service_bonus(base: f64, days: f64) -> f64`
- `vacation_pay(salary: f64, days: f64) -> f64`
- `total_benefits(base: f64, salary: f64, days: f64) -> f64`

## Ejemplo
```blood
assert close(severance(1800000.0, 360.0), 1800000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_prestaciones.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
