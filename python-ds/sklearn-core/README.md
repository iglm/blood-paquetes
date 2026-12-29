# sklearn-core

Subconjunto educativo del núcleo de scikit-learn, reimplementado en Blood
puro (namespace `sklearn_core`) para el carril python-ds de
`iglm/blood-paquetes`. Es código original de la casa: no copia código de
scikit-learn (BSD-3-Clause, citado solo como referencia de método y de
nombres de la API) y no pretende paridad con la librería real.

## Propósito

Las piezas mínimas para enseñar el flujo clásico de machine learning
supervisado y no supervisado sobre matrices densas pequeñas: ajustar,
predecir, partir datos, escalar y medir.

## Funciones

- `linear_regression_fit(xs, ys)` — regresión lineal simple por mínimos
  cuadrados; devuelve `LinearModel { coef, intercept }`.
- `linear_regression_fit_multiple(x, y)` — regresión múltiple pequeña por
  ecuaciones normales con eliminación gaussiana y pivoteo parcial.
- `linear_predict(model, row)` — predicción lineal de una fila.
- `sigmoid(z)` — sigmoide logística numéricamente estable.
- `logistic_regression_fit(x, y, learning_rate, iterations)` — regresión
  logística binaria por descenso de gradiente en lote completo desde pesos
  cero, sin regularización; etiquetas 0/1.
- `logistic_predict_proba(model, row)` y `logistic_predict(model, row)` —
  probabilidad de la clase 1 y clase predicha con umbral 0,5.
- `kmeans(x, k, max_iterations, seed)` — k-means de Lloyd con centroides
  iniciales tomados de la mezcla con semilla; devuelve etiquetas,
  centroides, inercia e iteraciones. Misma semilla, mismo resultado.
- `train_test_split(n, test_fraction, seed)` — índices de entrenamiento y
  prueba con semilla determinista; el conteo de prueba es el techo de la
  fracción por n. No estratifica.
- `standard_scaler_fit(x)`, `standard_scaler_transform_row(scaler, row)` y
  `standard_scaler_transform(scaler, x)` — escalado con desviación estándar
  poblacional, la convención de scikit-learn; columna constante con escala 1.
- `confusion_matrix(y_true, y_pred)` — matriz binaria con la clase 1 como
  positiva (`true_positive`, `false_positive`, `true_negative`,
  `false_negative`).
- `accuracy_score`, `precision_score`, `recall_score`, `f1_score` — métricas
  de clasificación binaria; denominador cero devuelve 0, la convención
  `zero_division=0`.
- `mean_squared_error`, `root_mean_squared_error`, `r2_score` — métricas de
  regresión; `r2_score` con `y_true` constante devuelve 1 si la predicción
  es perfecta y 0 en caso contrario.

Los errores se declaran con el enum `Error`: `Invalid`, `LengthMismatch`,
`TooFew`, `Singular` y `BadLabel`.

## Ejemplo verificado

```blood
let simple: LinearModel = linear_regression_fit([1.0, 2.0, 3.0, 4.0], [2.0, 4.0, 5.0, 8.0])?
assert std.f64.abs(simple.coef[0] - 1.9) < 0.000001
assert std.f64.abs(linear_predict(simple, [5.0])? - 9.5) < 0.000001
assert std.f64.abs(accuracy_score([1, 1, 0, 0], [1, 0, 0, 0])? - 0.75) < 0.000001
```

Los valores completos están en `lib_tests.blood`: 6 pruebas, 58 aserciones,
contrastadas contra cálculo independiente.

## Uso

```sh
blood check
blood test
blood lint
```

## Estado y límites honestos

Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0), sin
dependencias (`caps: []`). Subconjunto educativo, no un reemplazo de
scikit-learn: solo matrices densas pequeñas en memoria, sin entrada dispersa,
sin pipelines, sin validación cruzada, sin regularización ni solvers
iterativos de producción. Las ecuaciones normales elevan al cuadrado el
número de condición, a diferencia de un solver QR o SVD, así que la
regresión múltiple es para pocas variables bien escaladas. La logística exige
elegir tasa de aprendizaje e iteraciones y escalar las variables antes en
datos reales. K-means usa inicialización por mezcla con semilla, no
k-means++. Nada publicado; Muse 1 integra copiando `python-ds/` a la raíz
de `iglm/blood-paquetes`.
