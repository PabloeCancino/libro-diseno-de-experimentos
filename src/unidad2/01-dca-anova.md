# 2.1 Diseño completamente al azar y ANOVA

## 2.1.1 El diseño completamente al azar

**Definición 2.1 (Diseño completamente al azar).** En un *diseño completamente al azar* (DCA) se comparan \\(k\\) tratamientos asignando el tratamiento \\(i\\) a \\(n\_i\\) unidades experimentales, elegidas al azar entre las \\(N = \sum\_{i=1}^k n\_i\\) disponibles, y el orden de las corridas se determina también al azar. Cuando \\(n\_1 = \cdots = n\_k = n\\) el diseño es **balanceado**.

El DCA es el diseño más simple y el adecuado cuando las unidades experimentales son homogéneas y no hay fuentes de variación conocidas que convenga bloquear. Los datos se organizan como en la tabla siguiente, donde \\(Y\_{ij}\\) es la respuesta de la réplica \\(j\\) del tratamiento \\(i\\).

| Tratamiento | Observaciones | Total | Media |
|---|---|---|---|
| 1 | \\(Y\_{11}, Y\_{12}, \dots, Y\_{1n\_1}\\) | \\(Y\_{1\cdot}\\) | \\(\bar{Y}\_{1\cdot}\\) |
| 2 | \\(Y\_{21}, Y\_{22}, \dots, Y\_{2n\_2}\\) | \\(Y\_{2\cdot}\\) | \\(\bar{Y}\_{2\cdot}\\) |
| \\(\vdots\\) | \\(\vdots\\) | \\(\vdots\\) | \\(\vdots\\) |
| \\(k\\) | \\(Y\_{k1}, Y\_{k2}, \dots, Y\_{kn\_k}\\) | \\(Y\_{k\cdot}\\) | \\(\bar{Y}\_{k\cdot}\\) |
| | | \\(Y\_{\cdot\cdot}\\) | \\(\bar{Y}\_{\cdot\cdot}\\) |

El punto en un subíndice indica suma sobre ese índice: \\(Y\_{i\cdot} = \sum\_{j} Y\_{ij}\\), \\(Y\_{\cdot\cdot} = \sum\_i \sum\_j Y\_{ij}\\), y la barra indica el promedio correspondiente: \\(\bar{Y}\_{i\cdot} = Y\_{i\cdot}/n\_i\\), \\(\bar{Y}\_{\cdot\cdot} = Y\_{\cdot\cdot}/N\\).

## 2.1.2 El modelo de efectos fijos

**Definición 2.2 (Modelo del DCA con efectos fijos).** Las observaciones del DCA se describen mediante

\\[
Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}, \qquad i = 1, \dots, k, \quad j = 1, \dots, n\_i,
\\]

donde \\(\mu\\) es la media global, \\(\tau\_i\\) es el efecto del tratamiento \\(i\\), con la restricción \\(\sum\_{i=1}^k n\_i \tau\_i = 0\\), y los errores \\(\varepsilon\_{ij}\\) son variables aleatorias independientes con distribución \\(\mathcal{N}(0, \sigma^2)\\).

En un diseño balanceado la restricción equivale a \\(\sum\_i \tau\_i = 0\\) y \\(\mu\\) es el promedio simple de las \\(\mu\_i\\), como en la Sección 1.2.4. Con \\(n\_i\\) distintos, \\(\mu = \sum\_i n\_i\mu\_i/N\\) es el promedio ponderado por el número de réplicas; esta convención simplifica los cálculos y no altera la hipótesis \\(H\_0\\), que en ambos casos afirma que todas las \\(\mu\_i\\) son iguales.

El modelo es de **efectos fijos** porque los \\(k\\) tratamientos fueron elegidos deliberadamente y las conclusiones se refieren solo a ellos. Si los tratamientos fueran una muestra aleatoria de una población grande de tratamientos posibles, el modelo sería de **efectos aleatorios** (Sección 2.6).

Bajo el modelo, \\(Y\_{ij} \sim \mathcal{N}(\mu\_i, \sigma^2)\\) con \\(\mu\_i = \mu + \tau\_i\\). La hipótesis de que los tratamientos no difieren se escribe de dos formas equivalentes:

\\[
H\_0: \mu\_1 = \mu\_2 = \cdots = \mu\_k \quad \Longleftrightarrow \quad H\_0: \tau\_1 = \tau\_2 = \cdots = \tau\_k = 0,
\\]

contra \\(H\_1\\): \\(\mu\_i \neq \mu\_l\\) para al menos un par \\((i, l)\\).

¿Por qué no comparar los tratamientos dos a dos con pruebas \\(t\\)? Porque con \\(k\\) tratamientos hay \\(\binom{k}{2}\\) pares y, si cada prueba se hace al nivel \\(\alpha\\), la probabilidad de declarar al menos una diferencia inexistente crece rápidamente. Con \\(k = 5\\) hay 10 comparaciones, y si fueran independientes esa probabilidad sería \\(1 - 0.95^{10} \approx 0.40\\). El análisis de varianza prueba \\(H\_0\\) con un solo estadístico y nivel exacto \\(\alpha\\).

## 2.1.3 Descomposición de la variabilidad

Definimos tres sumas de cuadrados:

\\[
SC\_T = \sum\_{i=1}^k \sum\_{j=1}^{n\_i} (Y\_{ij} - \bar{Y}\_{\cdot\cdot})^2, \qquad
SC\_{Trat} = \sum\_{i=1}^k n\_i (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})^2, \qquad
SC\_E = \sum\_{i=1}^k \sum\_{j=1}^{n\_i} (Y\_{ij} - \bar{Y}\_{i\cdot})^2.
\\]

\\(SC\_T\\) mide la variabilidad total de los datos, \\(SC\_{Trat}\\) la variabilidad entre las medias de los tratamientos y \\(SC\_E\\) la variabilidad dentro de los tratamientos.

**Teorema 2.1 (Identidad fundamental del ANOVA).** \\(SC\_T = SC\_{Trat} + SC\_E\\).

*Demostración.* Sumamos y restamos \\(\bar{Y}\_{i\cdot}\\) dentro del cuadrado:

\\[
SC\_T = \sum\_{i}\sum\_{j} \left[ (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}) + (Y\_{ij} - \bar{Y}\_{i\cdot}) \right]^2
= SC\_{Trat} + SC\_E + 2\sum\_{i} (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}) \sum\_{j} (Y\_{ij} - \bar{Y}\_{i\cdot}).
\\]

Para cada \\(i\\), la suma interior es \\(\sum\_j (Y\_{ij} - \bar{Y}\_{i\cdot}) = Y\_{i\cdot} - n\_i \bar{Y}\_{i\cdot} = 0\\), de modo que el término cruzado se anula. \\(\blacksquare\\)

Para el cálculo a mano conviene usar las fórmulas equivalentes

\\[
SC\_T = \sum\_{i}\sum\_{j} Y\_{ij}^2 - \frac{Y\_{\cdot\cdot}^2}{N}, \qquad
SC\_{Trat} = \sum\_{i=1}^k \frac{Y\_{i\cdot}^2}{n\_i} - \frac{Y\_{\cdot\cdot}^2}{N}, \qquad
SC\_E = SC\_T - SC\_{Trat}.
\\]

## 2.1.4 Esperanzas de los cuadrados medios

Cada suma de cuadrados tiene asociados sus **grados de libertad**: \\(N - 1\\) para \\(SC\_T\\), \\(k - 1\\) para \\(SC\_{Trat}\\) y \\(N - k\\) para \\(SC\_E\\). Los **cuadrados medios** son los cocientes \\(CM\_{Trat} = SC\_{Trat}/(k-1)\\) y \\(CM\_E = SC\_E/(N-k)\\).

**Teorema 2.2.** Bajo el modelo de la Definición 2.2,

\\[
\mathbb{E}[CM\_E] = \sigma^2, \qquad
\mathbb{E}[CM\_{Trat}] = \sigma^2 + \frac{\sum\_{i=1}^k n\_i \tau\_i^2}{k - 1}.
\\]

*Demostración.* Para cada tratamiento, \\(S\_i^2 = \frac{1}{n\_i - 1}\sum\_j (Y\_{ij} - \bar{Y}\_{i\cdot})^2\\) es la varianza muestral de \\(n\_i\\) observaciones independientes con varianza \\(\sigma^2\\), así que \\(\mathbb{E}[S\_i^2] = \sigma^2\\). Como \\(SC\_E = \sum\_i (n\_i - 1) S\_i^2\\),

\\[
\mathbb{E}[SC\_E] = \sigma^2 \sum\_{i=1}^k (n\_i - 1) = (N - k)\sigma^2,
\\]

y se sigue la primera igualdad. Para la segunda, escribimos \\(\bar{Y}\_{i\cdot} = \mu + \tau\_i + \bar{\varepsilon}\_{i\cdot}\\) y \\(\bar{Y}\_{\cdot\cdot} = \mu + \bar{\varepsilon}\_{\cdot\cdot}\\), donde se usó \\(\sum\_i n\_i\tau\_i = 0\\). Entonces

\\[
SC\_{Trat} = \sum\_i n\_i (\tau\_i + \bar{\varepsilon}\_{i\cdot} - \bar{\varepsilon}\_{\cdot\cdot})^2
= \sum\_i n\_i \tau\_i^2 + 2\sum\_i n\_i \tau\_i(\bar{\varepsilon}\_{i\cdot} - \bar{\varepsilon}\_{\cdot\cdot}) + \sum\_i n\_i(\bar{\varepsilon}\_{i\cdot} - \bar{\varepsilon}\_{\cdot\cdot})^2.
\\]

El término cruzado tiene esperanza cero. Para el último, \\(\sum\_i n\_i(\bar{\varepsilon}\_{i\cdot} - \bar{\varepsilon}\_{\cdot\cdot})^2 = \sum\_i n\_i \bar{\varepsilon}\_{i\cdot}^2 - N \bar{\varepsilon}\_{\cdot\cdot}^2\\), y como \\(\mathbb{E}[\bar{\varepsilon}\_{i\cdot}^2] = \sigma^2/n\_i\\) y \\(\mathbb{E}[\bar{\varepsilon}\_{\cdot\cdot}^2] = \sigma^2/N\\), su esperanza es \\(k\sigma^2 - \sigma^2 = (k-1)\sigma^2\\). Por lo tanto \\(\mathbb{E}[SC\_{Trat}] = \sum\_i n\_i\tau\_i^2 + (k-1)\sigma^2\\). \\(\blacksquare\\)

El teorema explica la lógica del análisis. \\(CM\_E\\) estima \\(\sigma^2\\) siempre. \\(CM\_{Trat}\\) estima \\(\sigma^2\\) cuando \\(H\_0\\) es cierta y tiende a ser mayor cuando es falsa. Su cociente debe ser cercano a 1 bajo \\(H\_0\\) y grande bajo \\(H\_1\\).

## 2.1.5 La prueba F

**Teorema 2.3.** Bajo el modelo de la Definición 2.2 y si \\(H\_0\\) es cierta, \\(SC\_{Trat}/\sigma^2 \sim \chi^2\_{k-1}\\) y \\(SC\_E/\sigma^2 \sim \chi^2\_{N-k}\\) son independientes, y por lo tanto

\\[
F\_0 = \frac{CM\_{Trat}}{CM\_E} \sim F\_{k-1,\\, N-k}.
\\]

El resultado es consecuencia del teorema de Cochran sobre formas cuadráticas de variables normales, que se demuestra en la Sección 2.5 (Teorema 2.10 y Corolario 2.2). La distribución de \\(SC\_E/\sigma^2\\) no depende de \\(H\_0\\): es \\(\chi^2\_{N-k}\\) por ser suma de las \\(k\\) variables independientes \\((n\_i - 1)S\_i^2/\sigma^2 \sim \chi^2\_{n\_i - 1}\\).

**Regla de decisión.** Se rechaza \\(H\_0\\) al nivel \\(\alpha\\) si \\(F\_0 > F\_{\alpha,\\, k-1,\\, N-k}\\), o equivalentemente si el valor \\(p = \mathbb{P}(F\_{k-1, N-k} > F\_0)\\) es menor que \\(\alpha\\).

Los cálculos se presentan en la **tabla de análisis de varianza**:

| Fuente de variación | Suma de cuadrados | Grados de libertad | Cuadrado medio | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Tratamientos | \\(SC\_{Trat}\\) | \\(k - 1\\) | \\(CM\_{Trat}\\) | \\(CM\_{Trat}/CM\_E\\) | \\(\mathbb{P}(F > F\_0)\\) |
| Error | \\(SC\_E\\) | \\(N - k\\) | \\(CM\_E\\) | | |
| Total | \\(SC\_T\\) | \\(N - 1\\) | | | |

## 2.1.6 Ejemplo completo

**Ejemplo 2.1 (Deshidratado de mango).** Retomamos el Ejemplo 1.1. Las 24 charolas se asignaron al azar a los cuatro métodos y se procesaron en orden aleatorio. La humedad residual (%) obtenida fue:

| Método | Humedad residual (%) | \\(Y\_{i\cdot}\\) | \\(\bar{Y}\_{i\cdot}\\) |
|---|---|---|---|
| Solar | 14.2, 15.1, 13.8, 14.9, 15.6, 14.4 | 88.0 | 14.667 |
| Convección | 12.1, 11.6, 12.8, 12.3, 11.9, 12.5 | 73.2 | 12.200 |
| Túnel | 11.8, 12.6, 11.2, 12.0, 12.9, 11.5 | 72.0 | 12.000 |
| Infrarrojo | 10.4, 9.8, 10.9, 10.1, 9.5, 10.7 | 61.4 | 10.233 |
| | | 294.6 | 12.275 |

Los datos están en `datos/u2_deshidratado_mango.csv`. Con \\(k = 4\\), \\(n = 6\\), \\(N = 24\\) y \\(\sum\_i\sum\_j Y\_{ij}^2 = 3682.64\\):

\\[
\frac{Y\_{\cdot\cdot}^2}{N} = \frac{294.6^2}{24} = 3616.215,
\\]

\\[
SC\_T = 3682.64 - 3616.215 = 66.425,
\\]

\\[
SC\_{Trat} = \frac{88.0^2 + 73.2^2 + 72.0^2 + 61.4^2}{6} - 3616.215 = 3676.033 - 3616.215 = 59.818,
\\]

\\[
SC\_E = 66.425 - 59.818 = 6.607.
\\]

| Fuente | SC | gl | CM | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Método | 59.818 | 3 | 19.939 | 60.36 | \\(3.3 \times 10^{-10}\\) |
| Error | 6.607 | 20 | 0.330 | | |
| Total | 66.425 | 23 | | | |

Como \\(F\_0 = 60.36\\) es mucho mayor que \\(F\_{0.05,\\,3,\\,20} = 3.10\\), se rechaza \\(H\_0\\): al menos un método produce una humedad residual media distinta. El análisis no dice todavía cuáles métodos difieren entre sí; para eso se usan las comparaciones múltiples de la Sección 2.2.

La Figura 2.1 muestra de dónde sale un cociente tan grande. Las medias de los métodos (segmentos negros) se alejan mucho de la media global (línea discontinua), mientras que las charolas de un mismo método quedan cerca de su media. Para la charola solar con 15.6 % de humedad, la desviación total respecto de \\(\bar{Y}\_{\cdot\cdot}\\) se parte en un tramo entre tratamientos, \\(\bar{Y}\_{1\cdot} - \bar{Y}\_{\cdot\cdot}\\), y uno dentro del tratamiento, \\(Y\_{1j} - \bar{Y}\_{1\cdot}\\). El Teorema 2.1 dice que, al elevar al cuadrado y sumar sobre todas las charolas, los dos tramos dan \\(SC\_{Trat}\\) y \\(SC\_E\\).

<figure class="figura">
<img src="../img/unidad2/anova-descomposicion.svg" alt="Humedad residual de las 24 charolas agrupadas por método. Solar queda arriba, alrededor de 14.7 %; convección y túnel cerca de 12 %; infrarrojo abajo, cerca de 10.2 %. Una línea discontinua marca la media global, 12.275 %. Para la charola solar de 15.6 % una flecha larga va de la media global a la media solar (entre tratamientos) y otra corta de la media solar a la observación (dentro)." width="720">
<figcaption><strong>Figura 2.1.</strong> Humedad residual por método en el Ejemplo 2.1, con la media de cada método y la media global. Las flechas descomponen la desviación de una observación en su parte entre tratamientos y su parte dentro del tratamiento. Generada con <code>graficas/u2_anova_descomposicion.py</code>.</figcaption>
</figure>

## 2.1.7 Estimación de los parámetros

Los estimadores de mínimos cuadrados de los parámetros del modelo son

\\[
\hat{\mu} = \bar{Y}\_{\cdot\cdot}, \qquad \hat{\tau}\_i = \bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}, \qquad \hat{\mu}\_i = \bar{Y}\_{i\cdot}, \qquad \hat{\sigma}^2 = CM\_E.
\\]

Como \\(\bar{Y}\_{i\cdot} \sim \mathcal{N}(\mu\_i, \sigma^2/n\_i)\\) y \\(CM\_E\\) es independiente de las medias, un intervalo de confianza de nivel \\(1 - \alpha\\) para \\(\mu\_i\\) es

\\[
\bar{Y}\_{i\cdot} \pm t\_{\alpha/2,\\, N-k} \sqrt{\frac{CM\_E}{n\_i}}.
\\]

En el Ejemplo 2.1, \\(t\_{0.025,\\,20} = 2.086\\) y \\(\sqrt{0.330/6} = 0.235\\), así que la semiamplitud es \\(0.49\\). Para el método infrarrojo el intervalo es \\(10.23 \pm 0.49\\), es decir, \\((9.74,\ 10.72)\\) por ciento de humedad.

La proporción de la variabilidad total explicada por los tratamientos es el **coeficiente de determinación** \\(R^2 = SC\_{Trat}/SC\_T\\). En el ejemplo, \\(R^2 = 59.818/66.425 = 0.90\\): el método explica el 90 % de la variación observada en la humedad residual.

> **Actividad 2.1.** Verifique a mano, con calculadora, la tabla de ANOVA del Ejemplo 2.1 usando las fórmulas de la Sección 2.1.3. Después calcule los intervalos de confianza del 95 % para las medias de los cuatro métodos y represéntelos en una gráfica. ¿Qué pares de intervalos no se traslapan?
