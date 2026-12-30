# r_lubridate — dates in Blood

Public calendar rules reimplemented from scratch. **License:** lubridate
is GPL; zero code copied. Dates as days since 1970-01-01.

16 real functions: leap year, days in year, days in month, days between
dates, add days, harvest date, weekday, month difference, add months as
total months, year and month from total months, day of year, quarter,
semester, days remaining in year and weeks between dates. Year, month and
day from absolute days are documented as a concept in this pass because
they require the full civil algorithm with verified integer division; they
are not faked with an affine formula.

Hand-known values: 2024 is leap and February has 29 days; 2025 is not;
1970-01-01 was Thursday, weekday 4 with Sunday 0; 1 March 2025 is day 60
of the year; flowering plus 210 days gives the generic coffee harvest
date example.

Status: cold-verified 2026-12-30 with Blood 0.0.26, 27 tests passed of
27 covering all 16 functions. Declared mechanical fixes: public functions
and integer floor in year-from-total-months and quarter.
