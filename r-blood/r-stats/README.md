# r-stats — subconjunto educativo del paquete stats de R en Blood

## Propósito

Reimplementación propia y pequeña, en Blood puro sin dependencias
(`caps: []`), del núcleo del paquete `stats` de R: descriptivos con las
convenciones por defecto de R, modelos lineales y logístico, pruebas t,
chi-cuadrado y ANOVA de un factor con valores p, densidad kernel
conceptual, distribución normal y aleatorios deterministas con semilla.
No es R ni lo reemplaza: es un subconjunto educativo verificable.

## Funciones

28 funciones públicas en el namespace `r_stats`: `r_mean`, `r_median`, `r_quantile`, `r_iqr`, `r_var`, `r_sd`, `r_mad`,
`r_cov`, `r_cor_pearson`, `r_cor_spearman`, `r_lm_simple`,
`r_lm_multiple`, `r_glm_logistic`, `r_glm_predict_proba`,
`r_t_test_one`, `r_t_test_two`, `r_chisq_gof`,
`r_chisq_independence`, `r_aov_one_factor`,
`r_density_bw_silverman`, `r_density_at`, `r_dnorm`, `r_pnorm`,
`r_qnorm`, `r_runif`, `r_rnorm`, `r_ecdf_at`, `r_ks_two_sample`.

Convenciones de R respetadas: varianza y covarianza muestrales (n − 1),
cuantil tipo 7, `mad` con constante 1,4826, coeficientes de `lm`/`glm`
con el intercepto primero, t de dos muestras de Welch (defecto de R),
chi-cuadrado de independencia sin corrección de Yates.

## Ejemplo verificado

```blood
let x: Vec<f64> = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
assert r_mean(x)? == 5.0
assert r_median(x)? == 4.5
```

## Uso

```sh
blood check
blood test
blood lint
```

## Estado y límites honestos

Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0):
9 pruebas y 67 aserciones contra valores conocidos de R en verde.
Límites: `lm` múltiple por ecuaciones normales (R usa QR; el número de
condición se eleva al cuadrado), `glm` logístico por descenso de
gradiente (R usa IRLS; exige tasa e iteraciones, sin regularización),
`density` conceptual en un punto sin rejilla ni FFT, `pnorm`/`qnorm`
aproximaciones documentadas (Abramowitz–Stegun y Acklam), `runif`/`rnorm`
con xorshift64 propio (misma distribución, valores distintos de R para la
misma semilla) y `ks` solo el estadístico D, sin valor p. Sin fórmulas
`y ~ x`, sin factores, sin NA. Código original MIT de la casa; R
(GPL) citado solo como referencia de método y nombres, sin copiar código.
