# numpy_core — NumPy core in Blood

A real, compilable subset of the NumPy API over `f64` vectors, in Blood 0.0.26. Functions: `arange`, `linspace`, `zeros`, `ones`, `sum`, `mean`, `var`, `std`, `min`, `max`, `argmin`, `argmax`, `cumsum`, `diff`, `dot`, `norm`, `clip`, `abs_vec`, `sqrt_vec`, `add`, `sub`, `mul`, `div`.

What it is NOT: not full NumPy. No BLAS, no general broadcasting, no multidimensional arrays or dtypes. Variance is population variance, like `numpy.var` by default.

Verified example in `lib_tests.blood`: `mean([1,2,3]) == 2`, `dot([1,2],[3,4]) == 11`, `norm([3,4]) == 5`.

Use: run `blood test` inside this folder.

Licence: NumPy is BSD-3-Clause; this is an original reimplementation of the public API, no copied code. Own code MIT. Author: Lucas Mateo Tabares Franco.
