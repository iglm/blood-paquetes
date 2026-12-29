# blood-paquetes — finance and commerce lane, wave 2 (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the finance and commerce lane of `iglm/blood-paquetes`: simple and compound interest, installments, amortization, discounts, Colombia VAT, withholdings, invoicing, inventory, break-even, cash flow, budgets, basic payroll, social benefits, currencies, money rounding, pricing with margin, commissions, subscriptions, receipts and balance sheets. Anti-overlap against wave 1: that wave delivered twenty `datos_*` packages (data and statistics); this one delivers twenty `finanzas_*` with no repeated name.

## Structure and flow
Each package lives in `finanzas/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, usage and status. The code is original house code; formulas are standard and cited Colombian rules are declared in each README and in `LICENCIAS.md`, without copying code from any source. Rates that change by regulation (withholdings, health, pension, market rates) enter as parameters: the package does not freeze current tables.

## Usage
```sh
cd finanzas/finanzas_iva
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0). Integration: Muse 1 copies `finanzas/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages green on `blood check`, `blood test` and `blood lint` (detail in `VERIFICACION.md`). Pending: cold verification by a distinct account and integration by Muse 1. Declared brakes: this is calculation, not tax, labor or accounting advice; the general 19% VAT rate and the social-benefit formulas are cited to their rules and must be reconfirmed before filing; invoicing does not issue electronic invoices or validate with DIAN. Nothing published.
