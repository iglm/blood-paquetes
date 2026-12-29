# Validez temporal de hechos

Hechos con ventana de validez y sustitución sin borrar.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa: sintaxis según la guía pública observada el 2026-12-29, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
if vigente_en(hecho, ahora) { } // invalid_at 0 = sin caducidad
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
