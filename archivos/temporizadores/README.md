# Temporizadores

Vencimientos y tiempo restante.

Implementación propia desde cero, sin portar código ajeno y sin licencia de origen que copiar. Blood es prealfa (0.0.26 según Muse 1): sintaxis real sin `println`, sin compilar ni ejecutar en esta entrega.

## Ejemplo

```blood
let t = nuevo(100, 60)
let r = restante(t, 130) // 30
```

## Pruebas

`lib_tests.blood` trae casos reales del uso en la casa; se corren con `blood test` cuando Lucas autorice ejecutar código.
