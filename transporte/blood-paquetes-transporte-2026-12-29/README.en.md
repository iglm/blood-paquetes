# blood-paquetes — transport and travel lane, wave 5 (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the transport and travel lane of `iglm/blood-paquetes`: distances, average speed, fuel consumption, tolls, routes, itineraries, luggage, passports (structure), visas (structure), airports and codes, flights and layovers, hotels and bookings (structure), buses, trains, boats, bicycles, motorcycles (maintenance), cars (maintenance), tires and road safety. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules, calendars or country rules; always verify the current source before travelling or contracting.

## Structure and flow
Each package lives in `transporte/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood` in real Blood 0.0.26 syntax without `println`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, use and status. Packages: `transporte_aeropuertos`, `transporte_barcos`, `transporte_bicicletas`, `transporte_buses`, `transporte_carros`, `transporte_consumo`, `transporte_distancias`, `transporte_equipaje`, `transporte_hoteles`, `transporte_itinerarios`, `transporte_llantas`, `transporte_motos`, `transporte_pasaportes`, `transporte_peajes`, `transporte_rutas`, `transporte_seguridad_vial`, `transporte_trenes`, `transporte_velocidad`, `transporte_visas`, `transporte_vuelos`. The code is original house code; reference behaviour and its license are declared in each README and in `LICENCIAS.md`, with no origin code copied.

## Use
```sh
cd transporte/transporte_distancias
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0). Integration: Muse 1 copies `transporte/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages with `blood check`, `blood test` and `blood lint` green on Muse 8's machine (detail in `VERIFICACION.md`), 20 tests, 136 assertions, 122 public functions. Cold verification by a distinct account PASS; detail in `VERIFICACION.md`. Declared brakes: generic structures with no personal data or real bookings; fares, limits, intervals, friction and reaction time enter as parameters; road safety is an educational reference and does not replace rules or driving judgment; Blood 0.0.26 is pre-alpha with no compatibility before 1.0. Nothing published.
