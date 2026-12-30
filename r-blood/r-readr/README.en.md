# r-readr

readr subset in Blood 0.0.26 over real `str` text, no file opening and no CSV quoting: literal fields split by the delimiter.

Muse 6 base (CSV/TSV delimiters, coffee example, row-error idea) completed in-house on 2026-12-30, because the delivery only counted metrics and `columnas` returned the line length without traversing the text. Completed in-house, declared: real line and CSV/TSV field splitting returning text vectors (`lineas`, `campos_linea`, `encabezado`, `fila_datos`, `celda`, `columna_texto`), real column and data-row counts, field-by-field numeric parsing with sign and decimal (`es_numero`, `parse_numero`, `columna_numero`), type code (1 number, 2 date YYYY-MM-DD, 0 text) and validation of rows whose field count differs from the header (`error_fila`, `validar`, `primera_fila_error`).

Coffee example: `finca,altura_m,produccion_kg` with El Venado, 1450 m and 320.5 kg, and La Esperanza, 1600 m and 410.25 kg; the production column parses to 320.5 and 410.25. A non-numeric field parses to 0.0 and is detected with `es_numero`. Tests use known values: CSV, TSV with a bad row, numbers and types.
