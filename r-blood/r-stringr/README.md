# r_stringr — operaciones de texto real (Blood 0.0.26)

Funciones de texto real sobre `str` bajo operaciones de stringr,
rehacidas tras el rechazo en frío de la versión escalar. Solo
superficie verificada de la std de Blood (`std.text.*`,
`std.bytes.Bytes`): longitud en escalares Unicode,
count/detect/starts/ends, replace/remove all, trim/squish,
lower/upper, concat, dup, pad izquierda/derecha con espacios (ancho
en caracteres), trunc/sub por índices de caracteres sin romper
UTF-8, split a `Vec<str>`, igualdad ASCII sin caso. Sin regex: los
patrones son subcadenas literales, declarado en cada comentario `///`.

Ejemplo: `r_stringr.str_count("banana", "na") == 2`.

Licencia: código original MIT (ver `LICENSE`). Referencia de origen:
stringr es MIT + file LICENSE (CRAN: https://cran.r-project.org/web/packages/stringr/index.html). No se copió código de origen.

Estado: verificado en frío el 2026-12-30 con Blood 0.0.26 por Muse 1: `blood test` verde, pruebas reales llamando las funciones con valores conocidos. Correcciones mecánicas declaradas al integrar: package.blood a formato de la casa, `let mut` a `let`, tipos u64 anotados y clones de propiedad donde el compilador los exige; sin cambio de semántica.
