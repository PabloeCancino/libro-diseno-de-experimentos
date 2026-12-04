# Notación y convenciones

A lo largo del texto se emplea la siguiente notación, salvo advertencia explícita en contrario.

## Diseños y modelos

| Símbolo | Significado |
|---|---|
| \\(k\\) o \\(a\\) | Número de tratamientos (niveles del factor) en un experimento de un factor; \\(a, b, c\\) son los niveles de los factores \\(A, B, C\\) en un factorial. |
| \\(n\_i\\), \\(n\\) | Número de réplicas del tratamiento \\(i\\); \\(n\\) cuando el diseño es balanceado. |
| \\(N = \sum\_i n\_i\\) | Número total de corridas experimentales. |
| \\(Y\_{ij}\\) | Observación \\(j\\)-ésima del tratamiento \\(i\\). |
| \\(\mu\\) | Media global del modelo. |
| \\(\tau\_i\\) | Efecto del tratamiento \\(i\\) (\\(\tau\_i = \mu\_i - \mu\\)), con la restricción \\(\sum\_i \tau\_i = 0\\) en el modelo de efectos fijos. |
| \\(\beta\_j\\), \\(\gamma\_l\\) | Efecto del bloque \\(j\\), o del factor de renglón y de columna en el cuadro latino. |
| \\((\tau\beta)\_{ij}\\) | Efecto de la interacción entre el nivel \\(i\\) de \\(A\\) y el nivel \\(j\\) de \\(B\\). |
| \\(\varepsilon\_{ij}\\) | Error aleatorio, con \\(\varepsilon\_{ij} \sim \mathcal{N}(0, \sigma^2)\\) independientes. |
| \\(\sigma^2\_\tau\\) | Componente de varianza de un factor aleatorio. |

## Modelo lineal

| Símbolo | Significado |
|---|---|
| \\(\mathbf{Y}\\), \\(\mathbf{X}\\), \\(\boldsymbol{\beta}\\) | Vector de observaciones, matriz de diseño y vector de parámetros en \\(\mathbf{Y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}\\) (Sección 2.5). |
| \\(\mathbf{1}\_m\\), \\(\mathbf{J}\_m\\) | Vector de \\(m\\) unos y matriz de \\(m \times m\\) de unos. |
| \\(\mathbf{P}\\), \\(\mathbf{P}\_1\\) | Proyectores ortogonales sobre el espacio columna de \\(\mathbf{X}\\) y sobre la recta de \\(\mathbf{1}\_N\\). |
| \\(\chi'^2\_r(\delta)\\), \\(F'\_{r\_1, r\_2}(\delta)\\) | Distribuciones \\(\chi^2\\) y \\(F\\) no centrales con parámetro de no centralidad \\(\delta\\). |
| \\(\mathbf{A}^{\top}\\), \\(\operatorname{tr}(\mathbf{A})\\), \\(\lvert\mathbf{A}\rvert\\) | Transpuesta, traza y determinante de una matriz. |

## Notación de puntos

| Símbolo | Significado |
|---|---|
| \\(Y\_{i\cdot} = \sum\_j Y\_{ij}\\) | Total del tratamiento \\(i\\). |
| \\(\bar{Y}\_{i\cdot} = Y\_{i\cdot}/n\_i\\) | Media del tratamiento \\(i\\). |
| \\(Y\_{\cdot\cdot}\\), \\(\bar{Y}\_{\cdot\cdot}\\) | Gran total y gran media. |

## Análisis de varianza

| Símbolo | Significado |
|---|---|
| \\(SC\_T\\), \\(SC\_{Trat}\\), \\(SC\_E\\) | Sumas de cuadrados total, de tratamientos y del error. |
| \\(gl\\) | Grados de libertad. |
| \\(CM = SC/gl\\) | Cuadrado medio. |
| \\(F\_0 = CM\_{Trat}/CM\_E\\) | Estadístico de prueba del ANOVA. |
| \\(F\_{\alpha,\, \nu\_1,\, \nu\_2}\\) | Cuantil superior \\(\alpha\\) de la distribución \\(F\\) con \\(\nu\_1\\) y \\(\nu\_2\\) grados de libertad. |
| \\(q\_{\alpha}(k, \nu)\\) | Cuantil superior \\(\alpha\\) del rango estudentizado (prueba de Tukey). |
| \\(H\_0\\), \\(H\_1\\) | Hipótesis nula y alternativa. |
| \\(\alpha\\), \\(\beta\\), \\(1-\beta\\) | Nivel de significancia, probabilidad de error tipo II y potencia. |
| \\(e\_{ij} = Y\_{ij} - \hat{Y}\_{ij}\\) | Residuo de la observación \\(ij\\). |

## Factoriales \\(2^k\\)

| Símbolo | Significado |
|---|---|
| \\(-1, +1\\) | Niveles bajo y alto de un factor codificado. |
| \\((1), a, b, ab, \dots\\) | Notación de Yates para los tratamientos (y sus totales). |
| \\(I = ABC\\) | Relación definidora de un diseño fraccionado. |

---

## Estructura de enunciados y tipografía

- **Definiciones:** se destacan con la cabecera **Definición** y fijan los objetos con precisión.
- **Resultados:** se jerarquizan como **Teorema**, **Proposición** o **Corolario**, con su demostración o, cuando excede el nivel del curso, con la referencia correspondiente.
- **Ejemplos:** se identifican como **Ejemplo** y desarrollan el cálculo completo, desde los datos hasta la conclusión práctica.
- **Laboratorio Python:** bloques de código ejecutables que reproducen los análisis del texto. Los conjuntos de datos están en la carpeta `datos/` del repositorio.
- **Actividad:** tareas para el trabajo en clase o en equipo, señaladas en el cuerpo de cada sección.
