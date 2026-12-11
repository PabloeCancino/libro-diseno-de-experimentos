# 2.5 El análisis de varianza como modelo lineal

En la Sección 2.1 el análisis de varianza se construyó con sumas y promedios, y el Teorema 2.3 se enunció sin demostración. Esta sección reformula el diseño completamente al azar en el lenguaje del álgebra lineal. La recompensa es doble: se obtiene una demostración completa de la prueba \\(F\\) y de su potencia, y se gana un marco que sirve sin cambios para todos los diseños de las unidades siguientes. Se supone conocida el álgebra matricial elemental (rango, traza, matrices simétricas y ortogonales) y la distribución normal multivariada.

## 2.5.1 Forma matricial del modelo

Ordenamos las \\(N\\) observaciones en un vector columna, primero las del tratamiento 1, luego las del tratamiento 2, y así sucesivamente:

\\[
\mathbf{Y} = (Y\_{11}, \dots, Y\_{1n\_1}, Y\_{21}, \dots, Y\_{2n\_2}, \dots, Y\_{k1}, \dots, Y\_{kn\_k})^{\top}.
\\]

Sea \\(\mathbf{1}\_m\\) el vector de \\(m\\) unos. El modelo de medias de celda \\(Y\_{ij} = \mu\_i + \varepsilon\_{ij}\\) se escribe

\\[
\mathbf{Y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}, \qquad
\mathbf{X} =
\begin{pmatrix}
\mathbf{1}\_{n\_1} & \mathbf{0} & \cdots & \mathbf{0} \\\\
\mathbf{0} & \mathbf{1}\_{n\_2} & \cdots & \mathbf{0} \\\\
\vdots & \vdots & \ddots & \vdots \\\\
\mathbf{0} & \mathbf{0} & \cdots & \mathbf{1}\_{n\_k}
\end{pmatrix}, \qquad
\boldsymbol{\beta} = \begin{pmatrix} \mu\_1 \\\\ \vdots \\\\ \mu\_k \end{pmatrix},
\\]

con \\(\boldsymbol{\varepsilon} \sim \mathcal{N}\_N(\mathbf{0}, \sigma^2\mathbf{I})\\). La matriz \\(\mathbf{X}\\), de tamaño \\(N \times k\\), es la **matriz de diseño**: su columna \\(i\\) es el indicador de las corridas que recibieron el tratamiento \\(i\\). Sus columnas son ortogonales y \\(\mathbf{X}^{\top}\mathbf{X} = \operatorname{diag}(n\_1, \dots, n\_k)\\), así que \\(\mathbf{X}\\) tiene rango completo \\(k\\).

El modelo de efectos \\(Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}\\) de la Definición 2.2 corresponde a la matriz \\(\mathbf{X}\_\* = [\\,\mathbf{1}\_N \mid \mathbf{X}\\,]\\), con \\(k + 1\\) columnas y parámetro \\((\mu, \tau\_1, \dots, \tau\_k)^{\top}\\). Como las columnas de \\(\mathbf{X}\\) suman \\(\mathbf{1}\_N\\), el rango de \\(\mathbf{X}\_\*\\) sigue siendo \\(k\\): hay más parámetros que dimensiones y los parámetros individuales no quedan determinados por la media de \\(\mathbf{Y}\\). Por eso la Definición 2.2 impuso la restricción \\(\sum\_i n\_i\tau\_i = 0\\). La noción que aclara qué se puede estimar sin restricciones es la siguiente.

**Definición 2.9 (Función estimable).** En el modelo \\(\mathbb{E}[\mathbf{Y}] = \mathbf{X}\boldsymbol{\beta}\\), una combinación lineal \\(\boldsymbol{\lambda}^{\top}\boldsymbol{\beta}\\) es *estimable* si existe un vector \\(\mathbf{a}\\) tal que \\(\mathbb{E}[\mathbf{a}^{\top}\mathbf{Y}] = \boldsymbol{\lambda}^{\top}\boldsymbol{\beta}\\) para todo \\(\boldsymbol{\beta}\\).

Como \\(\mathbb{E}[\mathbf{a}^{\top}\mathbf{Y}] = \mathbf{a}^{\top}\mathbf{X}\boldsymbol{\beta}\\), la condición equivale a \\(\boldsymbol{\lambda}^{\top} = \mathbf{a}^{\top}\mathbf{X}\\): las funciones estimables son las combinaciones de los renglones de la matriz de diseño. En el modelo de efectos, los renglones de \\(\mathbf{X}\_\*\\) son de la forma \\((1, 0, \dots, 1, \dots, 0)\\), de modo que \\(\mu + \tau\_i\\) es estimable y también lo es todo **contraste** \\(\sum\_i c\_i\tau\_i\\) con \\(\sum\_i c\_i = 0\\), por ser igual a \\(\sum\_i c\_i(\mu + \tau\_i)\\). En cambio, \\(\tau\_1\\) por sí solo no es estimable: su valor depende de la restricción elegida. Las comparaciones de la Sección 2.2 son contrastes, y por eso sus conclusiones no dependen de esa elección.

## 2.5.2 Mínimos cuadrados como proyección

Sea \\(V = \\{\mathbf{X}\mathbf{b} : \mathbf{b} \in \mathbb{R}^k\\}\\) el espacio columna de \\(\mathbf{X}\\). Todo valor posible de \\(\mathbb{E}[\mathbf{Y}]\\) está en \\(V\\), y estimar por mínimos cuadrados es buscar el punto de \\(V\\) más cercano a \\(\mathbf{Y}\\).

**Definición 2.10 (Proyector ortogonal).** Una matriz \\(\mathbf{P}\\) de \\(N \times N\\) es un *proyector ortogonal* si es simétrica e idempotente: \\(\mathbf{P}^{\top} = \mathbf{P}\\) y \\(\mathbf{P}^2 = \mathbf{P}\\). Proyecta sobre su espacio columna, y su rango es igual a su traza.

La última afirmación se debe a que los valores propios de una matriz idempotente solo pueden ser 0 o 1, y la traza es su suma.

**Teorema 2.8.** Sea \\(\mathbf{P} = \mathbf{X}(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\\). Entonces \\(\mathbf{P}\\) es el proyector ortogonal sobre \\(V\\), y \\(\hat{\mathbf{Y}} = \mathbf{P}\mathbf{Y}\\) es el único punto de \\(V\\) que minimiza \\(\lVert \mathbf{Y} - \mathbf{v} \rVert^2\\). El estimador de mínimos cuadrados \\(\hat{\boldsymbol{\beta}} = (\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{Y}\\) es la solución de las **ecuaciones normales** \\(\mathbf{X}^{\top}\mathbf{X}\boldsymbol{\beta} = \mathbf{X}^{\top}\mathbf{Y}\\). En el diseño completamente al azar, \\(\hat{\mu}\_i = \bar{Y}\_{i\cdot}\\) y \\(\hat{\mathbf{Y}}\\) repite cada media de tratamiento \\(n\_i\\) veces.

*Demostración.* La simetría de \\(\mathbf{P}\\) es inmediata y \\(\mathbf{P}^2 = \mathbf{X}(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{X}(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top} = \mathbf{P}\\). Además \\(\mathbf{P}\mathbf{X} = \mathbf{X}\\), así que \\(\mathbf{P}\\) deja fijo a \\(V\\), y \\(\mathbf{P}\mathbf{Y} \in V\\) para todo \\(\mathbf{Y}\\). El vector \\(\mathbf{Y} - \mathbf{P}\mathbf{Y}\\) es ortogonal a \\(V\\), porque \\(\mathbf{X}^{\top}(\mathbf{I} - \mathbf{P}) = \mathbf{0}\\). Para cualquier \\(\mathbf{v} \in V\\), el vector \\(\mathbf{P}\mathbf{Y} - \mathbf{v}\\) está en \\(V\\) y, por el teorema de Pitágoras,

\\[
\lVert \mathbf{Y} - \mathbf{v} \rVert^2 = \lVert \mathbf{Y} - \mathbf{P}\mathbf{Y} \rVert^2 + \lVert \mathbf{P}\mathbf{Y} - \mathbf{v} \rVert^2,
\\]

que es mínimo si y solo si \\(\mathbf{v} = \mathbf{P}\mathbf{Y}\\). Escribir \\(\mathbf{v} = \mathbf{X}\boldsymbol{\beta}\\) y pedir \\(\mathbf{X}^{\top}(\mathbf{Y} - \mathbf{X}\boldsymbol{\beta}) = \mathbf{0}\\) da las ecuaciones normales. En el DCA, \\(\mathbf{X}^{\top}\mathbf{Y} = (Y\_{1\cdot}, \dots, Y\_{k\cdot})^{\top}\\) y \\((\mathbf{X}^{\top}\mathbf{X})^{-1} = \operatorname{diag}(1/n\_1, \dots, 1/n\_k)\\), de donde \\(\hat{\mu}\_i = Y\_{i\cdot}/n\_i\\). \\(\blacksquare\\)

En el DCA el proyector tiene una forma explícita: \\(\mathbf{P}\\) es diagonal por bloques, con bloques \\(\frac{1}{n\_i}\mathbf{J}\_{n\_i}\\), donde \\(\mathbf{J}\_m\\) es la matriz de \\(m \times m\\) con todas sus entradas iguales a 1. Del mismo modo, \\(\mathbf{P}\_1 = \frac{1}{N}\mathbf{J}\_N\\) es el proyector sobre la recta generada por \\(\mathbf{1}\_N\\), y \\(\mathbf{P}\_1\mathbf{Y} = \bar{Y}\_{\cdot\cdot}\mathbf{1}\_N\\).

## 2.5.3 Las sumas de cuadrados como formas cuadráticas

Como \\(\mathbf{1}\_N \in V\\), se tiene \\(\mathbf{P}\mathbf{P}\_1 = \mathbf{P}\_1\mathbf{P} = \mathbf{P}\_1\\), y la matriz identidad se descompone en tres proyectores ortogonales entre sí:

\\[
\mathbf{I} = \mathbf{P}\_1 + (\mathbf{P} - \mathbf{P}\_1) + (\mathbf{I} - \mathbf{P}),
\\]

con trazas \\(1\\), \\(k - 1\\) y \\(N - k\\). Las tres piezas descomponen \\(\mathbb{R}^N\\) en la recta de las constantes, el subespacio de los vectores de \\(V\\) ortogonales a \\(\mathbf{1}\_N\\) y el complemento ortogonal de \\(V\\). Al aplicarlas a \\(\mathbf{Y}\\) se obtienen exactamente las sumas de cuadrados de la Sección 2.1.3:

\\[
SC\_{Trat} = \lVert (\mathbf{P} - \mathbf{P}\_1)\mathbf{Y} \rVert^2 = \mathbf{Y}^{\top}(\mathbf{P} - \mathbf{P}\_1)\mathbf{Y}, \qquad
SC\_E = \lVert (\mathbf{I} - \mathbf{P})\mathbf{Y} \rVert^2 = \mathbf{Y}^{\top}(\mathbf{I} - \mathbf{P})\mathbf{Y},
\\]

y \\(SC\_T = \mathbf{Y}^{\top}(\mathbf{I} - \mathbf{P}\_1)\mathbf{Y}\\). En efecto, la entrada \\(ij\\) de \\((\mathbf{P} - \mathbf{P}\_1)\mathbf{Y}\\) es \\(\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}\\) y la de \\((\mathbf{I} - \mathbf{P})\mathbf{Y}\\) es el residuo \\(Y\_{ij} - \bar{Y}\_{i\cdot}\\). La identidad fundamental del Teorema 2.1 es el teorema de Pitágoras para la descomposición ortogonal \\((\mathbf{I} - \mathbf{P}\_1)\mathbf{Y} = (\mathbf{P} - \mathbf{P}\_1)\mathbf{Y} + (\mathbf{I} - \mathbf{P})\mathbf{Y}\\), y los **grados de libertad son las dimensiones** de los subespacios correspondientes.

**Proposición 2.9 (Esperanza de una forma cuadrática).** Si \\(\mathbb{E}[\mathbf{Y}] = \mathbf{m}\\), \\(\operatorname{Cov}(\mathbf{Y}) = \boldsymbol{\Sigma}\\) y \\(\mathbf{A}\\) es una matriz simétrica, entonces \\(\mathbb{E}[\mathbf{Y}^{\top}\mathbf{A}\mathbf{Y}] = \operatorname{tr}(\mathbf{A}\boldsymbol{\Sigma}) + \mathbf{m}^{\top}\mathbf{A}\mathbf{m}\\).

*Demostración.* Un escalar es igual a su traza y la traza es invariante bajo permutaciones cíclicas, así que \\(\mathbf{Y}^{\top}\mathbf{A}\mathbf{Y} = \operatorname{tr}(\mathbf{A}\mathbf{Y}\mathbf{Y}^{\top})\\). Por linealidad de la esperanza y de la traza, \\(\mathbb{E}[\mathbf{Y}^{\top}\mathbf{A}\mathbf{Y}] = \operatorname{tr}(\mathbf{A}\\,\mathbb{E}[\mathbf{Y}\mathbf{Y}^{\top}]) = \operatorname{tr}(\mathbf{A}(\boldsymbol{\Sigma} + \mathbf{m}\mathbf{m}^{\top})) = \operatorname{tr}(\mathbf{A}\boldsymbol{\Sigma}) + \mathbf{m}^{\top}\mathbf{A}\mathbf{m}\\). \\(\blacksquare\\)

Con \\(\boldsymbol{\Sigma} = \sigma^2\mathbf{I}\\) y \\(\mathbf{m} = \mathbf{X}\boldsymbol{\beta}\\), la proposición da en una línea el Teorema 2.2. Para el error, \\((\mathbf{I} - \mathbf{P})\mathbf{m} = \mathbf{0}\\) y \\(\mathbb{E}[SC\_E] = \sigma^2\operatorname{tr}(\mathbf{I} - \mathbf{P}) = (N - k)\sigma^2\\). Para los tratamientos, la entrada \\(ij\\) de \\((\mathbf{P} - \mathbf{P}\_1)\mathbf{m}\\) es \\(\mu\_i - \mu = \tau\_i\\), y por lo tanto \\(\mathbb{E}[SC\_{Trat}] = (k - 1)\sigma^2 + \sum\_i n\_i\tau\_i^2\\).

## 2.5.4 El teorema de Cochran

Para pasar de las esperanzas a las distribuciones hacen falta dos definiciones.

**Definición 2.11 (Distribuciones \\(\chi^2\\) y \\(F\\) no centrales).** Si \\(Z\_1, \dots, Z\_r\\) son independientes con \\(Z\_l \sim \mathcal{N}(\eta\_l, 1)\\), la variable \\(\sum\_l Z\_l^2\\) tiene distribución **\\(\chi^2\\) no central** con \\(r\\) grados de libertad y parámetro de no centralidad \\(\delta = \sum\_l \eta\_l^2\\), que se denota \\(\chi'^2\_r(\delta)\\). Si \\(U \sim \chi'^2\_{r\_1}(\delta)\\) y \\(W \sim \chi^2\_{r\_2}\\) son independientes, el cociente \\((U/r\_1)/(W/r\_2)\\) tiene distribución **\\(F\\) no central** \\(F'\_{r\_1, r\_2}(\delta)\\). Con \\(\delta = 0\\) se recuperan las distribuciones centrales.

Que la distribución de \\(\sum\_l Z\_l^2\\) dependa de las medias \\(\eta\_l\\) solo a través de \\(\delta\\) es consecuencia de la invariancia de la normal multivariada estándar bajo rotaciones: una matriz ortogonal que lleve el vector \\((\eta\_1, \dots, \eta\_r)\\) a \\((\sqrt{\delta}, 0, \dots, 0)\\) no cambia la norma del vector \\(\mathbf{Z}\\).

**Teorema 2.10 (Cochran).** Sean \\(\mathbf{A}\_1, \dots, \mathbf{A}\_s\\) matrices simétricas de \\(N \times N\\) con \\(\mathbf{A}\_1 + \cdots + \mathbf{A}\_s = \mathbf{I}\\) y rangos \\(r\_1, \dots, r\_s\\).

(a) Si \\(r\_1 + \cdots + r\_s = N\\), entonces cada \\(\mathbf{A}\_l\\) es un proyector ortogonal y \\(\mathbf{A}\_l\mathbf{A}\_m = \mathbf{0}\\) para \\(l \neq m\\).

(b) Si además \\(\mathbf{Y} \sim \mathcal{N}\_N(\mathbf{m}, \sigma^2\mathbf{I})\\), las formas cuadráticas \\(Q\_l = \mathbf{Y}^{\top}\mathbf{A}\_l\mathbf{Y}/\sigma^2\\) son independientes y

\\[
Q\_l \sim \chi'^2\_{r\_l}(\delta\_l), \qquad \delta\_l = \frac{\mathbf{m}^{\top}\mathbf{A}\_l\mathbf{m}}{\sigma^2}.
\\]

*Demostración.* (a) Sea \\(V\_l\\) el espacio columna de \\(\mathbf{A}\_l\\), de dimensión \\(r\_l\\). Para todo \\(\mathbf{x}\\), \\(\mathbf{x} = \sum\_l \mathbf{A}\_l\mathbf{x}\\) con \\(\mathbf{A}\_l\mathbf{x} \in V\_l\\), así que \\(\mathbb{R}^N = V\_1 + \cdots + V\_s\\). Como las dimensiones suman \\(N\\), la suma es directa: cada vector se escribe de manera única como suma de elementos de los \\(V\_l\\). Tomemos \\(\mathbf{x} \in V\_m\\). Por un lado \\(\mathbf{x} = \mathbf{x}\\) es una descomposición con un solo sumando, en \\(V\_m\\); por otro, \\(\mathbf{x} = \sum\_l \mathbf{A}\_l\mathbf{x}\\). Por la unicidad, \\(\mathbf{A}\_m\mathbf{x} = \mathbf{x}\\) y \\(\mathbf{A}\_l\mathbf{x} = \mathbf{0}\\) para \\(l \neq m\\). Aplicado a \\(\mathbf{x} = \mathbf{A}\_m\mathbf{y}\\), esto da \\(\mathbf{A}\_m^2\mathbf{y} = \mathbf{A}\_m\mathbf{y}\\) y \\(\mathbf{A}\_l\mathbf{A}\_m\mathbf{y} = \mathbf{0}\\) para todo \\(\mathbf{y}\\). Cada \\(\mathbf{A}\_m\\) es simétrica e idempotente, es decir, un proyector ortogonal.

(b) Por (a), los subespacios \\(V\_l\\) son ortogonales entre sí: si \\(\mathbf{u} = \mathbf{A}\_l\mathbf{x}\\) y \\(\mathbf{w} = \mathbf{A}\_m\mathbf{y}\\), entonces \\(\mathbf{u}^{\top}\mathbf{w} = \mathbf{x}^{\top}\mathbf{A}\_l\mathbf{A}\_m\mathbf{y} = 0\\). Elegimos una base ortonormal \\(\mathbf{q}\_1, \dots, \mathbf{q}\_N\\) de \\(\mathbb{R}^N\\) formada por bases ortonormales de \\(V\_1, \dots, V\_s\\), y sea \\(I\_l\\) el conjunto de índices de los vectores que generan \\(V\_l\\). Las variables \\(W\_t = \mathbf{q}\_t^{\top}\mathbf{Y}/\sigma\\) son normales, con varianza 1 y covarianzas \\(\mathbf{q}\_t^{\top}\mathbf{q}\_u = 0\\), y por lo tanto independientes, con medias \\(\eta\_t = \mathbf{q}\_t^{\top}\mathbf{m}/\sigma\\). Como \\(\mathbf{A}\_l\mathbf{Y} = \sum\_{t \in I\_l} (\mathbf{q}\_t^{\top}\mathbf{Y})\mathbf{q}\_t\\),

\\[
Q\_l = \frac{\lVert \mathbf{A}\_l\mathbf{Y} \rVert^2}{\sigma^2} = \sum\_{t \in I\_l} W\_t^2.
\\]

Las \\(Q\_l\\) dependen de conjuntos ajenos de las \\(W\_t\\), así que son independientes, y cada una es una suma de \\(r\_l\\) cuadrados de normales independientes con varianza 1, con \\(\sum\_{t \in I\_l}\eta\_t^2 = \lVert \mathbf{A}\_l\mathbf{m} \rVert^2/\sigma^2 = \mathbf{m}^{\top}\mathbf{A}\_l\mathbf{m}/\sigma^2\\). \\(\blacksquare\\)

**Corolario 2.2 (Distribución del estadístico \\(F\\)).** Bajo el modelo de la Definición 2.2, \\(SC\_E/\sigma^2 \sim \chi^2\_{N-k}\\) y \\(SC\_{Trat}/\sigma^2 \sim \chi'^2\_{k-1}(\lambda)\\) son independientes, con

\\[
\lambda = \frac{1}{\sigma^2}\sum\_{i=1}^k n\_i\tau\_i^2,
\qquad\text{y por lo tanto}\qquad
F\_0 = \frac{CM\_{Trat}}{CM\_E} \sim F'\_{k-1,\\,N-k}(\lambda).
\\]

En particular, bajo \\(H\_0\\) se tiene \\(\lambda = 0\\) y \\(F\_0 \sim F\_{k-1,\\,N-k}\\), que es el Teorema 2.3, y con diseño balanceado \\(\lambda = n\sum\_i\tau\_i^2/\sigma^2\\), que es el Teorema 2.6.

*Demostración.* Se aplica el Teorema 2.10 a \\(\mathbf{A}\_1 = \mathbf{P}\_1\\), \\(\mathbf{A}\_2 = \mathbf{P} - \mathbf{P}\_1\\) y \\(\mathbf{A}\_3 = \mathbf{I} - \mathbf{P}\\), cuyos rangos \\(1\\), \\(k - 1\\) y \\(N - k\\) suman \\(N\\). Los parámetros de no centralidad se calcularon al final de la Sección 2.5.3: \\(\mathbf{m}^{\top}(\mathbf{I} - \mathbf{P})\mathbf{m} = 0\\) y \\(\mathbf{m}^{\top}(\mathbf{P} - \mathbf{P}\_1)\mathbf{m} = \sum\_i n\_i\tau\_i^2\\). El cociente de las dos formas cuadráticas, divididas entre sus grados de libertad, tiene la distribución \\(F\\) indicada por la Definición 2.11. \\(\blacksquare\\)

## 2.5.5 Ejemplo

**Ejemplo 2.4.** Para ver la geometría con números pequeños, tomemos \\(k = 3\\) tratamientos con \\(n = 2\\) réplicas y

\\[
\mathbf{Y} = (2, 4, 5, 7, 8, 10)^{\top}.
\\]

Las medias de tratamiento son 3, 6 y 9, y la gran media es 6. Las proyecciones son

\\[
\mathbf{P}\_1\mathbf{Y} = (6, 6, 6, 6, 6, 6)^{\top}, \qquad
(\mathbf{P} - \mathbf{P}\_1)\mathbf{Y} = (-3, -3, 0, 0, 3, 3)^{\top}, \qquad
(\mathbf{I} - \mathbf{P})\mathbf{Y} = (-1, 1, -1, 1, -1, 1)^{\top}.
\\]

Los tres vectores suman \\(\mathbf{Y}\\) y son ortogonales dos a dos; por ejemplo, el producto interno de los dos últimos es \\(3 - 3 + 0 + 0 - 3 + 3 = 0\\). Sus normas al cuadrado dan \\(SC\_{Trat} = 36\\) y \\(SC\_E = 6\\), y \\(SC\_T = 42\\) es la norma al cuadrado de \\(\mathbf{Y} - 6\cdot\mathbf{1}\_6 = (-4, -2, -1, 1, 2, 4)^{\top}\\). Las trazas de los proyectores son \\(1\\), \\(2\\) y \\(3\\), los grados de libertad de la media, los tratamientos y el error. El estadístico es \\(F\_0 = (36/2)/(6/3) = 9\\).

La Figura 2.6 dibuja la descomposición del vector centrado \\(\mathbf{Y} - \bar{Y}\_{\cdot\cdot}\mathbf{1}\_6\\). Su proyección sobre el subespacio de los tratamientos es \\((\mathbf{P} - \mathbf{P}\_1)\mathbf{Y}\\), y lo que sobra, el residuo, sale perpendicular a ese subespacio. Las tres flechas forman un triángulo rectángulo, y el teorema de Pitágoras aplicado a él es la identidad \\(42 = 36 + 6\\).

<figure class="figura">
<img src="../img/unidad2/anova-proyeccion.svg" alt="Esquema de un triángulo rectángulo apoyado en un plano. Desde el origen, una flecha azul sobre el plano representa (P − P1)Y, con norma al cuadrado 36; desde su punta sube una flecha naranja perpendicular al plano, (I − P)Y, con norma al cuadrado 6; la hipotenusa negra va del origen a Y menos la gran media, con norma al cuadrado 42." width="680">
<figcaption><strong>Figura 2.6.</strong> El análisis de varianza del Ejemplo 2.4 como proyección ortogonal. El plano representa el subespacio de los tratamientos ortogonal a \(\mathbf{1}\); las longitudes de las flechas son proporcionales a \(6\), \(\sqrt{6}\) y \(\sqrt{42}\). Generada con <code>graficas/u2_proyeccion.py</code>.</figcaption>
</figure>

## 2.5.6 Alcance del enfoque

Nada de lo anterior es exclusivo del diseño completamente al azar. En cada diseño del curso, la tabla de análisis de varianza corresponde a una descomposición de \\(\mathbb{R}^N\\) en subespacios ortogonales, uno por fuente de variación, cuyas dimensiones son los grados de libertad: bloques y tratamientos en la Unidad 3, efectos principales e interacciones en las Unidades 4 y 5. Cuando el diseño es **balanceado**, esos subespacios son ortogonales y las sumas de cuadrados no dependen del orden en que se agregan los términos al modelo. Cuando no lo es, los subespacios dejan de ser ortogonales y aparecen las sumas de cuadrados de tipo I, II y III que reportan los programas, que responden a preguntas distintas (Ejercicio 7 de la Unidad 4). Esta es la razón matemática de la recomendación, repetida a lo largo del libro, de planear experimentos balanceados.

> **Actividad 2.5.** (a) Para el Ejemplo 2.4, escriba explícitamente las matrices \\(\mathbf{X}\\), \\(\mathbf{P}\\) y \\(\mathbf{P}\_1\\), y verifique que \\(\mathbf{P} - \mathbf{P}\_1\\) es simétrica e idempotente. (b) Con la Proposición 2.9, calcule \\(\mathbb{E}[SC\_T]\\) en el modelo de la Definición 2.2 y explique por qué \\(SC\_T/(N - 1)\\) no estima \\(\sigma^2\\) cuando \\(H\_0\\) es falsa. (c) Reproduzca los cálculos con el código de la Sección 2.7.8.
