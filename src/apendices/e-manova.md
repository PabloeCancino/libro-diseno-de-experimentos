# E. Extensión opcional: análisis multivariado de varianza (MANOVA)

*Este apéndice no forma parte del temario obligatorio. Se dirige a quien quiera ver cómo se generaliza el análisis de varianza cuando cada unidad experimental produce varias respuestas. Supone la Sección 2.5 y conocimientos de la distribución normal multivariada.*

## E.1 Varias respuestas a la vez

En el Ejemplo 2.1 se midió una sola respuesta, la humedad residual. En la práctica, cada charola de mango deshidratado se evalúa en varias características: la humedad, la vitamina C retenida y el cambio de color respecto de la fruta fresca. Podría hacerse un ANOVA por respuesta, pero hay dos objeciones. La primera es la de la Sección 2.1.2: con varias pruebas al nivel \\(\alpha\\), la probabilidad de declarar al menos una diferencia inexistente crece. La segunda es más de fondo: las respuestas están correlacionadas, y los ANOVA separados ignoran esa información. Dos métodos pueden no diferir en ninguna respuesta por separado y diferir claramente en una combinación de ellas. El análisis multivariado de varianza (MANOVA) prueba la igualdad de los vectores de medias con un solo procedimiento que toma en cuenta la estructura de covarianza.

## E.2 El modelo

**Definición E.1 (Modelo MANOVA de un factor).** Con \\(k\\) tratamientos, \\(n\_i\\) réplicas y \\(p\\) respuestas, las observaciones son vectores \\(\mathbf{y}\_{ij} \in \mathbb{R}^p\\) con

\\[
\mathbf{y}\_{ij} = \boldsymbol{\mu} + \boldsymbol{\tau}\_i + \boldsymbol{\varepsilon}\_{ij}, \qquad \sum\_{i=1}^k n\_i\boldsymbol{\tau}\_i = \mathbf{0},
\\]

donde los errores \\(\boldsymbol{\varepsilon}\_{ij}\\) son independientes con distribución \\(\mathcal{N}\_p(\mathbf{0}, \boldsymbol{\Sigma})\\) y \\(\boldsymbol{\Sigma}\\) es definida positiva. La hipótesis es \\(H\_0: \boldsymbol{\tau}\_1 = \cdots = \boldsymbol{\tau}\_k = \mathbf{0}\\).

Si se acomodan las observaciones como renglones de una matriz \\(\mathbf{Y}\\) de \\(N \times p\\), el modelo es \\(\mathbf{Y} = \mathbf{X}\mathbf{B} + \mathcal{E}\\), con la misma matriz de diseño \\(\mathbf{X}\\) de la Sección 2.5, una matriz de parámetros \\(\mathbf{B}\\) de \\(k \times p\\) y renglones de \\(\mathcal{E}\\) independientes \\(\mathcal{N}\_p(\mathbf{0}, \boldsymbol{\Sigma})\\). Cada columna de \\(\mathbf{Y}\\) sigue el modelo univariado de la Definición 2.2.

## E.3 Matrices de sumas de cuadrados y productos cruzados

Las sumas de cuadrados se reemplazan por matrices de \\(p \times p\\):

\\[
\mathbf{H} = \sum\_{i=1}^k n\_i(\bar{\mathbf{y}}\_{i\cdot} - \bar{\mathbf{y}}\_{\cdot\cdot})(\bar{\mathbf{y}}\_{i\cdot} - \bar{\mathbf{y}}\_{\cdot\cdot})^{\top} = \mathbf{Y}^{\top}(\mathbf{P} - \mathbf{P}\_1)\mathbf{Y},
\\]

\\[
\mathbf{E} = \sum\_{i=1}^k\sum\_{j=1}^{n\_i}(\mathbf{y}\_{ij} - \bar{\mathbf{y}}\_{i\cdot})(\mathbf{y}\_{ij} - \bar{\mathbf{y}}\_{i\cdot})^{\top} = \mathbf{Y}^{\top}(\mathbf{I} - \mathbf{P})\mathbf{Y},
\\]

y \\(\mathbf{T} = \mathbf{Y}^{\top}(\mathbf{I} - \mathbf{P}\_1)\mathbf{Y} = \mathbf{H} + \mathbf{E}\\). La identidad se sigue de la descomposición de la identidad en proyectores de la Sección 2.5.3, igual que el Teorema 2.1. En la diagonal de \\(\mathbf{H}\\) y \\(\mathbf{E}\\) están las sumas de cuadrados de tratamientos y del error de cada respuesta; fuera de ella, los productos cruzados que miden cómo covarían las respuestas entre tratamientos y dentro de ellos. \\(\mathbf{E}/(N - k)\\) es un estimador insesgado de \\(\boldsymbol{\Sigma}\\).

## E.4 La distribución de Wishart

La distribución de Wishart es al MANOVA lo que la \\(\chi^2\\) es al ANOVA.

**Definición E.2 (Distribución de Wishart).** Si \\(\mathbf{z}\_1, \dots, \mathbf{z}\_m\\) son independientes con distribución \\(\mathcal{N}\_p(\mathbf{0}, \boldsymbol{\Sigma})\\), la matriz aleatoria \\(\mathbf{W} = \sum\_{l=1}^m \mathbf{z}\_l\mathbf{z}\_l^{\top}\\) tiene distribución de *Wishart* con \\(m\\) grados de libertad y matriz de escala \\(\boldsymbol{\Sigma}\\), que se denota \\(\mathbf{W} \sim W\_p(m, \boldsymbol{\Sigma})\\).

Con \\(p = 1\\) y \\(\boldsymbol{\Sigma} = \sigma^2\\), \\(W\_1(m, \sigma^2)\\) es la distribución de \\(\sigma^2\chi^2\_m\\). Si \\(m \ge p\\), \\(\mathbf{W}\\) es invertible con probabilidad 1 y tiene densidad, que no necesitaremos.

**Proposición E.1.** Sea \\(\mathbf{W} \sim W\_p(m, \boldsymbol{\Sigma})\\).

(a) \\(\mathbb{E}[\mathbf{W}] = m\boldsymbol{\Sigma}\\).

(b) Si \\(\mathbf{C}\\) es una matriz de \\(q \times p\\), entonces \\(\mathbf{C}\mathbf{W}\mathbf{C}^{\top} \sim W\_q(m, \mathbf{C}\boldsymbol{\Sigma}\mathbf{C}^{\top})\\). En particular, para todo \\(\mathbf{a} \neq \mathbf{0}\\), \\(\mathbf{a}^{\top}\mathbf{W}\mathbf{a}/\mathbf{a}^{\top}\boldsymbol{\Sigma}\mathbf{a} \sim \chi^2\_m\\).

(c) Si \\(\mathbf{W}\_1 \sim W\_p(m\_1, \boldsymbol{\Sigma})\\) y \\(\mathbf{W}\_2 \sim W\_p(m\_2, \boldsymbol{\Sigma})\\) son independientes, entonces \\(\mathbf{W}\_1 + \mathbf{W}\_2 \sim W\_p(m\_1 + m\_2, \boldsymbol{\Sigma})\\).

*Demostración.* (a) \\(\mathbb{E}[\mathbf{z}\_l\mathbf{z}\_l^{\top}] = \operatorname{Cov}(\mathbf{z}\_l) = \boldsymbol{\Sigma}\\) para cada \\(l\\). (b) \\(\mathbf{C}\mathbf{W}\mathbf{C}^{\top} = \sum\_l (\mathbf{C}\mathbf{z}\_l)(\mathbf{C}\mathbf{z}\_l)^{\top}\\) y los \\(\mathbf{C}\mathbf{z}\_l\\) son independientes con distribución \\(\mathcal{N}\_q(\mathbf{0}, \mathbf{C}\boldsymbol{\Sigma}\mathbf{C}^{\top})\\). Con \\(\mathbf{C} = \mathbf{a}^{\top}\\), \\(\mathbf{a}^{\top}\mathbf{W}\mathbf{a} = \sum\_l (\mathbf{a}^{\top}\mathbf{z}\_l)^2\\) es una suma de \\(m\\) cuadrados de normales independientes con varianza \\(\mathbf{a}^{\top}\boldsymbol{\Sigma}\mathbf{a}\\). (c) Se concatenan las dos colecciones de vectores. \\(\blacksquare\\)

**Teorema E.1 (Cochran multivariado).** Bajo el modelo de la Definición E.1, \\(\mathbf{E} \sim W\_p(N - k, \boldsymbol{\Sigma})\\), y si \\(H\_0\\) es cierta, \\(\mathbf{H} \sim W\_p(k - 1, \boldsymbol{\Sigma})\\), independiente de \\(\mathbf{E}\\).

*Demostración.* Sea \\(\mathbf{q}\_1, \dots, \mathbf{q}\_N\\) una base ortonormal de \\(\mathbb{R}^N\\) adaptada a la descomposición \\(\mathbf{I} = \mathbf{P}\_1 + (\mathbf{P} - \mathbf{P}\_1) + (\mathbf{I} - \mathbf{P})\\), como en la demostración del Teorema 2.10, y sean \\(I\_2\\) e \\(I\_3\\) los índices de los vectores que generan las imágenes de \\(\mathbf{P} - \mathbf{P}\_1\\) y de \\(\mathbf{I} - \mathbf{P}\\). Definimos \\(\mathbf{u}\_t = \mathbf{Y}^{\top}\mathbf{q}\_t \in \mathbb{R}^p\\). Entonces

\\[
\mathbf{H} = \sum\_{t \in I\_2} \mathbf{u}\_t\mathbf{u}\_t^{\top}, \qquad \mathbf{E} = \sum\_{t \in I\_3} \mathbf{u}\_t\mathbf{u}\_t^{\top}.
\\]

Cada \\(\mathbf{u}\_t = \sum\_r q\_{tr}\mathbf{y}\_r\\) es una combinación lineal de los renglones de \\(\mathbf{Y}\\), que son normales e independientes con covarianza \\(\boldsymbol{\Sigma}\\). Por lo tanto los \\(\mathbf{u}\_t\\) son conjuntamente normales, con \\(\operatorname{Cov}(\mathbf{u}\_t, \mathbf{u}\_s) = (\mathbf{q}\_t^{\top}\mathbf{q}\_s)\boldsymbol{\Sigma}\\), que es \\(\boldsymbol{\Sigma}\\) si \\(t = s\\) y la matriz cero si \\(t \neq s\\). Así, los \\(\mathbf{u}\_t\\) son independientes con covarianza \\(\boldsymbol{\Sigma}\\). Sus medias son \\(\mathbb{E}[\mathbf{u}\_t] = (\mathbf{X}\mathbf{B})^{\top}\mathbf{q}\_t\\), que se anulan para \\(t \in I\_3\\) porque \\((\mathbf{I} - \mathbf{P})\mathbf{X} = \mathbf{0}\\), y para \\(t \in I\_2\\) cuando \\(H\_0\\) es cierta, porque entonces todas las columnas de \\(\mathbf{X}\mathbf{B}\\) son constantes y \\((\mathbf{P} - \mathbf{P}\_1)\mathbf{X}\mathbf{B} = \mathbf{0}\\). Como \\(\lvert I\_2 \rvert = k - 1\\) e \\(\lvert I\_3 \rvert = N - k\\), la Definición E.2 da el resultado, y la independencia se debe a que \\(\mathbf{H}\\) y \\(\mathbf{E}\\) dependen de conjuntos ajenos de los \\(\mathbf{u}\_t\\). \\(\blacksquare\\)

## E.5 Los estadísticos de prueba

En el caso univariado, la prueba compara \\(SC\_{Trat}\\) con \\(SC\_E\\) mediante su cociente. Con matrices, el análogo de ese cociente es \\(\mathbf{E}^{-1}\mathbf{H}\\), y la información de esa matriz está en sus valores propios \\(\theta\_1 \ge \theta\_2 \ge \cdots \ge \theta\_s > 0\\), donde \\(s = \min(p, k - 1)\\) es el rango de \\(\mathbf{H}\\). Se supone \\(N - k \ge p\\), para que \\(\mathbf{E}\\) sea invertible. Los valores propios son reales y no negativos, porque \\(\mathbf{E}^{-1}\mathbf{H}\\) es semejante a la matriz simétrica semidefinida positiva \\(\mathbf{E}^{-1/2}\mathbf{H}\mathbf{E}^{-1/2}\\).

**Proposición E.2 (Invariancia).** Si las respuestas se transforman como \\(\mathbf{y} \mapsto \mathbf{A}\mathbf{y} + \mathbf{c}\\), con \\(\mathbf{A}\\) invertible, los valores propios de \\(\mathbf{E}^{-1}\mathbf{H}\\) no cambian.

*Demostración.* Las nuevas matrices son \\(\mathbf{A}\mathbf{H}\mathbf{A}^{\top}\\) y \\(\mathbf{A}\mathbf{E}\mathbf{A}^{\top}\\), porque el vector \\(\mathbf{c}\\) se cancela al restar medias. Entonces \\((\mathbf{A}\mathbf{E}\mathbf{A}^{\top})^{-1}\mathbf{A}\mathbf{H}\mathbf{A}^{\top} = (\mathbf{A}^{\top})^{-1}\mathbf{E}^{-1}\mathbf{H}\mathbf{A}^{\top}\\), que es semejante a \\(\mathbf{E}^{-1}\mathbf{H}\\). \\(\blacksquare\\)

La proposición explica por qué todos los estadísticos razonables son funciones de los \\(\theta\_j\\): sus conclusiones no deben depender de las unidades de medida de las respuestas ni de que se usen, por ejemplo, la humedad y la materia seca en lugar de la humedad sola. No existe, sin embargo, un único estadístico óptimo cuando \\(s > 1\\), y se usan cuatro.

**Definición E.3.** Los estadísticos de prueba del MANOVA son:

\\[
\begin{aligned}
\text{Lambda de Wilks:} \quad & \Lambda = \frac{\lvert\mathbf{E}\rvert}{\lvert\mathbf{E} + \mathbf{H}\rvert} = \prod\_{j=1}^s \frac{1}{1 + \theta\_j}, \\\\
\text{Traza de Pillai:} \quad & V = \operatorname{tr}\left[\mathbf{H}(\mathbf{H} + \mathbf{E})^{-1}\right] = \sum\_{j=1}^s \frac{\theta\_j}{1 + \theta\_j}, \\\\
\text{Traza de Hotelling-Lawley:} \quad & U = \operatorname{tr}\left(\mathbf{E}^{-1}\mathbf{H}\right) = \sum\_{j=1}^s \theta\_j, \\\\
\text{Raíz mayor de Roy:} \quad & \theta\_1.
\end{aligned}
\\]

Se rechaza \\(H\_0\\) cuando \\(\Lambda\\) es pequeña o cuando \\(V\\), \\(U\\) o \\(\theta\_1\\) son grandes. La igualdad de cada definición con su expresión en valores propios se debe a que el determinante y la traza son el producto y la suma de los valores propios, y a que \\(\mathbf{E}^{-1}(\mathbf{E} + \mathbf{H}) = \mathbf{I} + \mathbf{E}^{-1}\mathbf{H}\\) tiene valores propios \\(1 + \theta\_j\\).

**Lema E.1.** Sea \\(\mathbf{A}\\) de \\(p \times p\\) definida positiva y \\(N > 0\\). La función \\(g(\boldsymbol{\Sigma}) = \lvert\boldsymbol{\Sigma}\rvert^{-N/2}\exp\left[-\tfrac{1}{2}\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\mathbf{A})\right]\\), definida en las matrices definidas positivas, alcanza su máximo en \\(\boldsymbol{\Sigma} = \mathbf{A}/N\\), con valor \\(\lvert\mathbf{A}/N\rvert^{-N/2}e^{-Np/2}\\).

*Demostración.* Sean \\(\lambda\_1, \dots, \lambda\_p > 0\\) los valores propios de \\(\mathbf{A}^{1/2}\boldsymbol{\Sigma}^{-1}\mathbf{A}^{1/2}\\). Como \\(\lvert\boldsymbol{\Sigma}\rvert^{-1} = \lvert\mathbf{A}\rvert^{-1}\prod\_j\lambda\_j\\) y \\(\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\mathbf{A}) = \sum\_j\lambda\_j\\),

\\[
\ln g(\boldsymbol{\Sigma}) = -\tfrac{N}{2}\ln\lvert\mathbf{A}\rvert + \sum\_{j=1}^p \left(\tfrac{N}{2}\ln\lambda\_j - \tfrac{1}{2}\lambda\_j\right).
\\]

Cada sumando es una función cóncava de \\(\lambda\_j\\) con máximo en \\(\lambda\_j = N\\). Que todos los \\(\lambda\_j\\) valgan \\(N\\) equivale a \\(\boldsymbol{\Sigma} = \mathbf{A}/N\\), y al sustituir se obtiene el valor máximo. \\(\blacksquare\\)

**Proposición E.3 (Wilks como razón de verosimilitudes).** El cociente de verosimilitudes maximizadas bajo \\(H\_0\\) y bajo el modelo completo es \\(\Lambda^{N/2}\\).

*Demostración.* La log-verosimilitud es \\(-\tfrac{Np}{2}\ln(2\pi) - \tfrac{N}{2}\ln\lvert\boldsymbol{\Sigma}\rvert - \tfrac{1}{2}\sum\_{i,j}(\mathbf{y}\_{ij} - \boldsymbol{\mu}\_i)^{\top}\boldsymbol{\Sigma}^{-1}(\mathbf{y}\_{ij} - \boldsymbol{\mu}\_i)\\). Para \\(\boldsymbol{\Sigma}\\) fija, la suma se minimiza con \\(\hat{\boldsymbol{\mu}}\_i = \bar{\mathbf{y}}\_{i\cdot}\\) en el modelo completo y con \\(\hat{\boldsymbol{\mu}} = \bar{\mathbf{y}}\_{\cdot\cdot}\\) bajo \\(H\_0\\), y en esos puntos vale \\(\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\mathbf{E})\\) y \\(\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\mathbf{T})\\), respectivamente. Por el Lema E.1, las verosimilitudes máximas son proporcionales a \\(\lvert\mathbf{E}/N\rvert^{-N/2}\\) y \\(\lvert\mathbf{T}/N\rvert^{-N/2}\\), con la misma constante. Su cociente es \\((\lvert\mathbf{E}\rvert/\lvert\mathbf{T}\rvert)^{N/2} = \Lambda^{N/2}\\). \\(\blacksquare\\)

**Proposición E.4 (El caso univariado).** Con \\(p = 1\\), los cuatro estadísticos son funciones monótonas del estadístico \\(F\_0\\) del ANOVA, y las cuatro pruebas coinciden con la prueba \\(F\\).

*Demostración.* Con \\(p = 1\\) hay un solo valor propio, \\(\theta\_1 = SC\_{Trat}/SC\_E = \frac{k - 1}{N - k}F\_0\\). Entonces \\(U = \theta\_1\\), \\(\Lambda = 1/(1 + \theta\_1)\\) y \\(V = \theta\_1/(1 + \theta\_1)\\), todas funciones monótonas de \\(F\_0\\). \\(\blacksquare\\)

### Distribuciones y aproximaciones \\(F\\)

Bajo \\(H\_0\\), por el Teorema E.1, la distribución de los \\(\theta\_j\\) depende solo de \\(p\\), \\(\nu\_H = k - 1\\) y \\(\nu\_E = N - k\\), y no de \\(\boldsymbol{\Sigma}\\) (por la Proposición E.2 se puede suponer \\(\boldsymbol{\Sigma} = \mathbf{I}\\)). La distribución exacta de \\(\Lambda\\), llamada lambda de Wilks \\(\Lambda(p, \nu\_H, \nu\_E)\\), es la de un producto de variables beta independientes (Anderson, 2003). En la práctica se usan aproximaciones \\(F\\). Con

\\[
s = \min(p, \nu\_H), \qquad m = \tfrac{1}{2}(\lvert p - \nu\_H\rvert - 1), \qquad n = \tfrac{1}{2}(\nu\_E - p - 1),
\\]

las más comunes, que son las que reporta R, son las siguientes.

- **Wilks (aproximación de Rao).** Con \\(t = \sqrt{(p^2\nu\_H^2 - 4)/(p^2 + \nu\_H^2 - 5)}\\) (o \\(t = 1\\) si el denominador no es positivo) y \\(w = \nu\_E + \nu\_H - (p + \nu\_H + 1)/2\\),
  \\[
  F = \frac{1 - \Lambda^{1/t}}{\Lambda^{1/t}}\cdot\frac{d\_2}{d\_1}, \qquad d\_1 = p\nu\_H, \qquad d\_2 = wt - \tfrac{1}{2}(p\nu\_H - 2).
  \\]
  Es exacta cuando \\(\min(p, \nu\_H) \le 2\\).
- **Pillai.** \\(F = \dfrac{2n + s + 1}{2m + s + 1}\cdot\dfrac{V}{s - V}\\), con \\(s(2m + s + 1)\\) y \\(s(2n + s + 1)\\) grados de libertad.
- **Hotelling-Lawley (aproximación de Pillai y Samson).** \\(F = \dfrac{2(sn + 1)\\,U}{s^2(2m + s + 1)}\\), con \\(s(2m + s + 1)\\) y \\(2(sn + 1)\\) grados de libertad.
- **Roy.** Con \\(r = \max(p, \nu\_H)\\), \\(F = \theta\_1(\nu\_E - r + \nu\_H)/r\\), con \\(r\\) y \\(\nu\_E - r + \nu\_H\\) grados de libertad. Es solo una cota superior, y la prueba resultante es liberal.

¿Cuál usar? Cuando las diferencias entre tratamientos se concentran en una sola dirección del espacio de respuestas (\\(\theta\_1\\) domina), la raíz de Roy y la traza de Hotelling-Lawley son las más potentes. Cuando se reparten en varias direcciones, la traza de Pillai es más potente y además es la más robusta ante la falta de normalidad y la heterogeneidad de las matrices de covarianza. Wilks ocupa un lugar intermedio y es la más usada por su relación con la razón de verosimilitudes. Si las cuatro coinciden, como en el ejemplo que sigue, la elección no importa.

## E.6 Ejemplo

**Ejemplo E.1 (Calidad del mango deshidratado).** En el experimento del Ejemplo 2.1, de cada charola se midieron además la vitamina C retenida (mg por 100 g de producto seco) y el cambio de color respecto de la fruta fresca (\\(\Delta E\\), adimensional). Los datos están en `datos/apE_mango_multivariado.csv`. Las medias son:

| Método | Humedad (%) | Vitamina C | \\(\Delta E\\) |
|---|---|---|---|
| Solar | 14.667 | 31.983 | 12.950 |
| Convección | 12.200 | 35.267 | 8.683 |
| Túnel | 12.000 | 35.617 | 9.050 |
| Infrarrojo | 10.233 | 33.633 | 10.500 |

Las matrices de sumas de cuadrados y productos cruzados, en el orden humedad, vitamina C, color, son

\\[
\mathbf{H} = \begin{pmatrix} 59.818 & -27.685 & 38.368 \\\\ -27.685 & 50.142 & -56.904 \\\\ 38.368 & -56.904 & 67.431 \end{pmatrix}, \qquad
\mathbf{E} = \begin{pmatrix} 6.607 & 5.480 & -0.850 \\\\ 5.480 & 16.543 & -2.983 \\\\ -0.850 & -2.983 & 7.298 \end{pmatrix}.
\\]

La diagonal de \\(\mathbf{H}\\) y de \\(\mathbf{E}\\) contiene las sumas de cuadrados de los tres ANOVA univariados; para la humedad son las del Ejemplo 2.1. La correlación residual entre humedad y vitamina C, \\(5.480/\sqrt{6.607 \cdot 16.543} = 0.52\\), indica que, dentro de un mismo método, las charolas que se secaron menos conservaron más vitamina C.

Los valores propios de \\(\mathbf{E}^{-1}\mathbf{H}\\) son \\(\theta\_1 = 23.943\\), \\(\theta\_2 = 3.227\\) y \\(\theta\_3 = 0.095\\). Con \\(p = 3\\), \\(\nu\_H = 3\\) y \\(\nu\_E = 20\\) se tiene \\(s = 3\\), \\(m = -0.5\\) y \\(n = 8\\), y:

| Estadístico | Valor | \\(F\\) aproximada | gl | Valor \\(p\\) |
|---|---|---|---|---|
| Wilks | 0.00866 | 29.49 | 9 y 43.96 | \\(8.5 \times 10^{-16}\\) |
| Pillai | 1.8105 | 10.15 | 9 y 60 | \\(2.7 \times 10^{-9}\\) |
| Hotelling-Lawley | 27.266 | 50.49 | 9 y 50 | \\(5.1 \times 10^{-22}\\) |
| Roy | 23.943 | 159.62 | 3 y 20 | \\(3.9 \times 10^{-14}\\) |

Los cuatro estadísticos rechazan \\(H\_0\\): los métodos difieren en su perfil de calidad. Los valores propios dicen algo más. El primero es mucho mayor que los otros dos, de modo que la mayor parte de la diferencia entre métodos ocurre en una sola combinación lineal de las respuestas, la que separa al secado solar (más húmedo, menos vitamina C, más cambio de color) de los demás. El tercero es casi nulo: en el espacio de tres respuestas, los cuatro vectores de medias se apartan poco de un plano. El estudio de esas combinaciones, el **análisis discriminante canónico**, queda fuera del alcance de este apéndice.

## E.7 El ejemplo en Python

`statsmodels` ajusta el MANOVA con una fórmula como la de los laboratorios. Para ver la teoría en acción, primero se calculan \\(\mathbf{H}\\), \\(\mathbf{E}\\) y los estadísticos directamente:

```python
import numpy as np
import pandas as pd
import scipy.stats as st
from statsmodels.multivariate.manova import MANOVA

datos = pd.read_csv("datos/apE_mango_multivariado.csv")
respuestas = ["humedad", "vitc", "color"]
Y = datos[respuestas].to_numpy()
grupos = datos["metodo"]
media = Y.mean(axis=0)

H = np.zeros((3, 3))
E = np.zeros((3, 3))
for g in grupos.unique():
    Yg = Y[grupos == g]
    d = Yg.mean(axis=0) - media
    H += len(Yg) * np.outer(d, d)
    E += (Yg - Yg.mean(axis=0)).T @ (Yg - Yg.mean(axis=0))

theta = np.sort(np.linalg.eigvals(np.linalg.solve(E, H)).real)[::-1]
p, nu_h, nu_e = 3, grupos.nunique() - 1, len(Y) - grupos.nunique()
s, m, n = min(p, nu_h), (abs(p - nu_h) - 1) / 2, (nu_e - p - 1) / 2

wilks = np.prod(1 / (1 + theta))
pillai = np.sum(theta / (1 + theta))
hotelling = np.sum(theta)
roy = theta[0]

t = np.sqrt((p**2 * nu_h**2 - 4) / (p**2 + nu_h**2 - 5)) if p**2 + nu_h**2 > 5 else 1
w = nu_e + nu_h - (p + nu_h + 1) / 2
d1, d2 = p * nu_h, w * t - (p * nu_h - 2) / 2
F_w = (1 - wilks**(1 / t)) / wilks**(1 / t) * d2 / d1

g1, g2 = s * (2 * m + s + 1), s * (2 * n + s + 1)
F_p = (2 * n + s + 1) / (2 * m + s + 1) * pillai / (s - pillai)

h2 = 2 * (s * n + 1)
F_h = h2 * hotelling / (s**2 * (2 * m + s + 1))

r = max(p, nu_h)
F_r = roy * (nu_e - r + nu_h) / r

print("Valores propios:", theta.round(4))
for nombre, valor, F, a, b in [("Wilks", wilks, F_w, d1, d2),
                               ("Pillai", pillai, F_p, g1, g2),
                               ("Hotelling-Lawley", hotelling, F_h, g1, h2),
                               ("Roy", roy, F_r, r, nu_e - r + nu_h)]:
    print(f"{nombre:>17}: {valor:9.5f}  F = {F:7.2f}  gl = ({a:.0f}, {b:.2f})"
          f"  p = {st.f.sf(F, a, b):.2g}")
```

La misma prueba con `statsmodels`:

```python
ajuste = MANOVA.from_formula("humedad + vitc + color ~ C(metodo)", data=datos)
print(ajuste.mv_test().results["C(metodo)"]["stat"])
```

Los valores de los cuatro estadísticos coinciden con los anteriores, y también las aproximaciones \\(F\\) de Wilks, Pillai y Roy. Para Hotelling-Lawley, `statsmodels` usa la aproximación de McKeon (1974), que da \\(F = 52.64\\) con 9 y 25.28 grados de libertad; es una aproximación distinta del mismo estadístico, no un error, y conduce a la misma conclusión.

## E.8 El ejemplo en R

En R el MANOVA es parte de la instalación básica:

```r
datos <- read.csv("datos/apE_mango_multivariado.csv")
datos$metodo <- factor(datos$metodo,
                       levels = c("Solar", "Conveccion", "Tunel", "Infrarrojo"))

ajuste <- manova(cbind(humedad, vitc, color) ~ metodo, data = datos)

for (prueba in c("Wilks", "Pillai", "Hotelling-Lawley", "Roy")) {
  print(summary(ajuste, test = prueba))
}

# Matrices H y E
summary(ajuste)$SS

# ANOVA univariado de cada respuesta
summary.aov(ajuste)
```

La salida reproduce la tabla del Ejemplo E.1, incluida la aproximación de Pillai y Samson para Hotelling-Lawley; R informa ese valor \\(p\\) solo como menor que \\(2.2 \times 10^{-16}\\). Los tres ANOVA univariados dan \\(F\_0 = 60.36\\), \\(20.21\\) y \\(61.60\\) para humedad, vitamina C y color.

## E.9 Supuestos y límites

El MANOVA supone normalidad multivariada de los errores, matrices de covarianza iguales en todos los tratamientos e independencia. La igualdad de covarianzas se prueba con la prueba \\(M\\) de Box, que es muy sensible a la falta de normalidad; por eso, ante dudas, se prefiere la traza de Pillai. Se necesitan más réplicas que respuestas por tratamiento, y en la práctica bastantes más, porque cada respuesta adicional consume un grado de libertad del error en la estimación de \\(\boldsymbol{\Sigma}\\). Finalmente, un MANOVA significativo dice que los vectores de medias difieren, pero no en qué respuestas ni entre qué tratamientos; para eso se siguen los ANOVA univariados, con una corrección por multiplicidad, o el análisis discriminante. El tratamiento completo de estos temas corresponde a un curso de análisis multivariado; una referencia clásica es Anderson (2003), y una más aplicada, Johnson y Wichern (2007).

> **Actividad E.1.** (a) Verifique numéricamente que \\(\Lambda = \lvert\mathbf{E}\rvert/\lvert\mathbf{E} + \mathbf{H}\rvert\\) coincide con \\(\prod\_j 1/(1 + \theta\_j)\\) en el Ejemplo E.1. (b) Multiplique la humedad por 10 y sume 100 a la vitamina C, y compruebe que los cuatro estadísticos no cambian, como afirma la Proposición E.2. (c) Ajuste el MANOVA solo con la humedad y la vitamina C. ¿Cuántos valores propios no nulos hay ahora, y cuál de las aproximaciones \\(F\\) es exacta?
