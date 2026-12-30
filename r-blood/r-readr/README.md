# r-readr

Subconjunto de readr en Blood 0.0.26 sobre texto `str` real, sin abrir archivos y sin comillas CSV: campos literales divididos por el delimitador.

Base de Muse 6 (delimitadores CSV/TSV, ejemplo de café, idea de error de fila) completada en casa el 2026-12-30, porque la entrega solo contaba métricas y `columnas` devolvía el largo de la línea sin recorrer el texto. Lo completado en casa, declarado: división real de líneas y campos CSV/TSV devolviendo vectores de texto (`lineas`, `campos_linea`, `encabezado`, `fila_datos`, `celda`, `columna_texto`), conteo real de columnas y filas de datos, parseo numérico campo a campo con signo y decimal (`es_numero`, `parse_numero`, `columna_numero`), código de tipo (1 número, 2 fecha AAAA-MM-DD, 0 texto) y validación de filas con campos distintos del encabezado (`error_fila`, `validar`, `primera_fila_error`).

Ejemplo de café: `finca,altura_m,produccion_kg` con El Venado, 1450 m y 320.5 kg, y La Esperanza, 1600 m y 410.25 kg; la columna de producción parsea a 320.5 y 410.25. Campo no numérico parsea a 0.0 y se detecta con `es_numero`. Pruebas con valores conocidos: CSV, TSV con fila mala, números y tipos.
