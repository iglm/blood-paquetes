# Búsqueda en carpetas

Recorrido por niveles con límite de profundidad y conteo.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa (0.0.26 según Muse 1): sintaxis real sin `println`, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
let b = nueva()
registrar(mut b, 2, false)
let n = archivos_hasta(b, 2) // 1
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
