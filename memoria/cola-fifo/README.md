# Cola FIFO

Cola de trabajos: primero en entrar, primero en salir.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa: sintaxis según la guía pública observada el 2026-12-29, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
let c = nueva()
encolar(mut c, 10)
let primero = desencolar(mut c) // .Some(10)
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
