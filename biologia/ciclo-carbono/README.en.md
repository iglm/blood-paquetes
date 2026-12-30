# biologia_ciclo_carbono — Carbon cycle

## Purpose
Carbon stocks and fluxes: stock, turnover time, sequestration, net production and CO2e. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `carbon_stock_t_ha(biomass_t_ha, carbon_fraction)` — biomass·carbon fraction
- `carbon_turnover_years(pool_t, flux_t_year)` — pool/flux
- `sequestration_rate(stock_start, stock_end, years)` — (final − initial stock)/years
- `net_ecosystem_production(gpp, respiration)` — GPP − total respiration
- `co2_equivalent(gas_mass_t, gwp)` — mass·global warming potential (CO2e)

## Example
`biologia_ciclo_carbono.carbon_stock_t_ha(120.0, 0.47)` = 56.4, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
