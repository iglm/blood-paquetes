# finanzas_nomina — Nómina básica

## Propósito
Salario diario y por hora, devengado con horas extra, deducciones con tarifas como parámetros, neto y costo empleador. Las tarifas de salud y pensión las aporta quien llama según la norma vigente. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `daily_wage(monthly_salary: f64) -> f64`
- `hourly_wage(monthly_salary: f64, monthly_hours: f64) -> f64 fails { Error }`
- `gross_pay(monthly_salary: f64, overtime_hours: f64, overtime_rate: f64) -> f64`
- `deductions(base: f64, health_rate: f64, pension_rate: f64) -> f64`
- `net_pay(gross: f64, health_rate: f64, pension_rate: f64, other: f64) -> f64`
- `employer_cost(salary: f64, burden_rate: f64) -> f64`

## Ejemplo
```blood
assert close(daily_wage(1800000.0), 60000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_nomina.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
