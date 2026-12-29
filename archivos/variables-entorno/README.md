# Variables de entorno

Lectura segura de entorno con defecto y lista permitida.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa (0.0.26 según Muse 1): sintaxis real sin `println`, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
let e = nuevo()
definir(mut e, "ZONA", "Bogota")
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
