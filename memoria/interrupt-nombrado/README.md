# Interrupt nombrado

Señal de parada con nombre y causa, sin matar a ciegas.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa: sintaxis según la guía pública observada el 2026-12-29, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
let i = nuevo("cuota")
disparar(mut i, "limite")
if debe_parar(i, "cuota") { }
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
