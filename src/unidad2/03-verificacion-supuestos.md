# 2.3 Verificación de los supuestos del modelo y transformaciones

La validez de la prueba \\(F\\) y de las comparaciones múltiples descansa en los supuestos del modelo de la Definición 2.2: los errores \\(\varepsilon\_{ij}\\) son **independientes**, tienen **distribución normal** con media cero y tienen **varianza constante** \\(\sigma^2\\) en todos los tratamientos. Como los errores no se observan, los supuestos se verifican a través de sus estimadores, los residuos.

**Definición 2.7 (Residuo).** El *residuo* de la observación \\(Y\_{ij}\\) es \\(e\_{ij} = Y\_{ij} - \hat{Y}\_{ij}\\), donde \\(\hat{Y}\_{ij} = \hat{\mu} + \hat{\tau}\_i = \bar{Y}\_{i\cdot}\\) es el valor ajustado. En el DCA, \\(e\_{ij} = Y\_{ij} - \bar{Y}\_{i\cdot}\\).

Los residuos suman cero dentro de cada tratamiento y \\(\sum\_i\sum\_j e\_{ij}^2 = SC\_E\\). Conviene trabajar también con los **residuos estandarizados** \\(d\_{ij} = e\_{ij}/\sqrt{CM\_E}\\); si el modelo es correcto, aproximadamente el 95 % de ellos cae en \\([-2, 2]\\) y valores fuera de \\([-3, 3]\\) señalan posibles datos atípicos. Como \\(\text{Var}(e\_{ij}) = \sigma^2(1 - 1/n\_i)\\), una versión más precisa son los **residuos estudentizados** \\(r\_{ij} = e\_{ij}/\sqrt{CM\_E(1 - 1/n\_i)}\\); con \\(n\_i = 6\\) el factor de corrección es \\(\sqrt{5/6} \approx 0.91\\), y la diferencia solo importa con pocas réplicas.

La verificación combina **gráficas**, que muestran el tipo de desviación, y **pruebas formales**, que cuantifican la evidencia. Las gráficas son la herramienta principal; las pruebas complementan.

## 2.3.1 Normalidad

**Gráfica de probabilidad normal (Q-Q).** Se ordenan los residuos \\(e\_{(1)} \le \cdots \le e\_{(N)}\\) y se grafican contra los cuantiles teóricos \\(z\_{(m)} = \Phi^{-1}\\!\left(\frac{m - 0.5}{N}\right)\\). Si los errores son normales, los puntos se alinean aproximadamente sobre una recta. Una curvatura en forma de S indica colas más ligeras o más pesadas que la normal; una curvatura en un solo sentido indica asimetría.

**Prueba de Shapiro-Wilk.** Prueba \\(H\_0\\): los datos provienen de una distribución normal. Su estadístico \\(W\\) toma valores en \\((0, 1]\\) y valores cercanos a 1 son compatibles con la normalidad. Es una de las pruebas de normalidad más potentes para muestras pequeñas y medianas.

El ANOVA es **robusto** a desviaciones moderadas de la normalidad, sobre todo en diseños balanceados, porque las medias de los tratamientos tienden a la normalidad por el teorema del límite central. Las desviaciones que más preocupan son la asimetría fuerte y los datos atípicos.

## 2.3.2 Varianza constante

**Gráfica de residuos contra valores ajustados.** Se grafican \\(e\_{ij}\\) contra \\(\bar{Y}\_{i\cdot}\\). Si la varianza es constante, los puntos forman una banda horizontal de ancho uniforme. Una forma de embudo, en la que la dispersión crece con la media, es el patrón más común de heterocedasticidad y suele corregirse con una transformación (Sección 2.3.6).

**Prueba de Bartlett.** Prueba \\(H\_0: \sigma\_1^2 = \cdots = \sigma\_k^2\\). Con \\(S\_i^2\\) las varianzas muestrales y \\(S\_p^2 = CM\_E\\), el estadístico es

\\[
\chi^2\_0 = \frac{(N-k)\ln S\_p^2 - \sum\_{i=1}^k (n\_i - 1)\ln S\_i^2}{1 + \dfrac{1}{3(k-1)}\left(\sum\_{i=1}^k \dfrac{1}{n\_i - 1} - \dfrac{1}{N-k}\right)},
\\]

que bajo \\(H\_0\\) tiene distribución aproximada \\(\chi^2\_{k-1}\\). Es muy sensible a la falta de normalidad: puede rechazar \\(H\_0\\) porque los datos no son normales aunque las varianzas sean iguales.

**Prueba de Levene.** Se calcula el ANOVA de un factor sobre las desviaciones absolutas \\(|Y\_{ij} - \bar{Y}\_{i\cdot}|\\). Si las varianzas son iguales, esas desviaciones tienen la misma media en todos los tratamientos. La variante de Brown-Forsythe usa la mediana del tratamiento en lugar de la media y es todavía más robusta. Por su robustez, Levene es preferible a Bartlett cuando la normalidad es dudosa.

## 2.3.3 Independencia

La independencia es el supuesto más importante y el que no se corrige después. Se protege durante el diseño, con la aleatorización y con la aplicación independiente del tratamiento a cada unidad, aunque la aleatorización sola no elimina dependencias estructurales como las submuestras o las mediciones repetidas sobre una misma unidad. Para verificarla se grafican los **residuos contra el orden de las corridas**. Una tendencia (los residuos crecen con el tiempo) o rachas largas de residuos del mismo signo indican que alguna variable cambió durante el experimento, como el desgaste de un equipo o la fatiga de un operador.

## 2.3.4 Aplicación al ejemplo

Para el Ejemplo 2.1 los residuos van de \\(-0.867\\) a \\(0.933\\) y los residuos estandarizados están todos en \\([-1.6, 1.7]\\), sin datos atípicos. Las pruebas formales dan:

| Supuesto | Prueba | Estadístico | Valor \\(p\\) |
|---|---|---|---|
| Normalidad | Shapiro-Wilk | \\(W = 0.966\\) | 0.562 |
| Varianza constante | Bartlett | \\(\chi^2\_0 = 1.02\\) | 0.796 |
| Varianza constante | Levene (media) | \\(F = 0.58\\) | 0.634 |

Ninguna prueba rechaza su hipótesis nula al 5 %. La Figura 2.3 muestra cómo se ven las gráficas cuando los supuestos se cumplen: los residuos forman una banda horizontal de ancho parejo en los cuatro métodos, todos dentro de \\(\pm 2\sqrt{CM\_E}\\), y en la gráfica Q-Q siguen la recta sin curvatura. Junto con las gráficas del laboratorio (Sección 2.7), concluimos que el modelo es adecuado y que las conclusiones de las Secciones 2.1 y 2.2 son confiables.

<figure class="figura">
<img src="../img/unidad2/residuos-ejemplo-2-1.svg" alt="Dos paneles. Izquierda: residuos contra valores ajustados, con los cuatro métodos en 10.2, 12.0, 12.2 y 14.7; los residuos van de −0.87 a 0.93 con la misma dispersión en todos los métodos y quedan entre las líneas de más y menos dos raíz de CME. Derecha: gráfica Q-Q con los 24 residuos ordenados alineados sobre una recta." width="760">
<figcaption><strong>Figura 2.3.</strong> Residuos del Ejemplo 2.1. Izquierda: residuos contra valores ajustados, con las líneas \(\pm 2\sqrt{CM_E}\). Derecha: gráfica Q-Q; la recta discontinua es la que seguirían los residuos con errores \(\mathcal{N}(0, CM_E)\); su pendiente es \(\sqrt{(1 - 1/6)\,CM_E}\) porque cada residuo resta la media de seis charolas. Generada con <code>graficas/u2_residuos_supuestos.py</code>.</figcaption>
</figure>

## 2.3.5 ¿Qué hacer si los supuestos no se cumplen?

- **Varianza no constante:** transformar la respuesta (logaritmo, raíz cuadrada, arcoseno), como se estudia en la Sección 2.3.6, o usar la prueba de Welch para medias con varianzas desiguales.
- **Falta de normalidad fuerte:** transformar, o usar una prueba no paramétrica como la de **Kruskal-Wallis**, que compara los rangos de las observaciones en lugar de sus valores. Para el Ejemplo 2.1 da \\(H = 19.55\\) con valor \\(p = 0.0002\\), la misma conclusión que el ANOVA.
- **Dependencia:** si se debe a una variable identificable (día, turno, operador), incorporarla como bloque en un nuevo experimento (Unidad 3).
- **Datos atípicos:** investigar la causa en la bitácora. Solo se elimina un dato si hay una razón documentada independiente de su valor, y el análisis se reporta con y sin él.

Cuando la varianza no es constante, la respuesta habitual es transformar los datos. Las secciones siguientes estudian esa herramienta, que se usa en todos los diseños del curso.

## 2.3.6 Transformaciones: cuando la varianza depende de la media

El análisis de varianza supone varianza constante. Hay respuestas para las que ese supuesto falla de manera sistemática: en los conteos de colonias, de defectos o de insectos, la varianza crece con la media; en las proporciones, la varianza es máxima cerca de 0.5 y pequeña cerca de 0 y de 1; en tiempos y concentraciones que varían en órdenes de magnitud, la desviación estándar suele ser proporcional a la media. En estos casos una **transformación** de la respuesta puede estabilizar la varianza y, con frecuencia, acercar los residuales a la normalidad.

**Proposición 2.5 (Método delta).** Sea \\(Y\\) una variable con media \\(\mu\\) y varianza \\(\sigma^2(\mu)\\), y \\(h\\) una función derivable. Si \\(\sigma(\mu)\\) es pequeña respecto de la escala en que \\(h\\) cambia de curvatura, entonces

\\[
\operatorname{Var}[h(Y)] \approx [h'(\mu)]^2\\,\sigma^2(\mu).
\\]

*Demostración (heurística).* El desarrollo de Taylor de primer orden alrededor de \\(\mu\\) da \\(h(Y) \approx h(\mu) + h'(\mu)(Y - \mu)\\). La varianza del lado derecho es \\([h'(\mu)]^2\operatorname{Var}(Y)\\). \\(\blacksquare\\)

**Corolario 2.1.** Si \\(\sigma(\mu) \propto \mu^{\alpha}\\), la transformación \\(h(y) = y^{1-\alpha}\\) (o \\(h(y) = \ln y\\) cuando \\(\alpha = 1\\)) produce varianza aproximadamente constante.

*Demostración.* Con \\(h(y) = y^{\lambda}\\) se tiene \\(h'(\mu) = \lambda\mu^{\lambda-1}\\) y, por la Proposición 2.5, la desviación estándar de \\(h(Y)\\) es aproximadamente proporcional a \\(\mu^{\lambda-1}\mu^{\alpha} = \mu^{\lambda - 1 + \alpha}\\), que no depende de \\(\mu\\) cuando \\(\lambda = 1 - \alpha\\). Para \\(\alpha = 1\\), \\(h(y) = \ln y\\) da \\(h'(\mu)\sigma(\mu) \propto \mu^{-1}\mu = 1\\). \\(\blacksquare\\)

Las transformaciones más usadas son:

| Tipo de respuesta | Relación | \\(\alpha\\) | Transformación |
|---|---|---|---|
| Conteos (Poisson) | \\(\sigma^2 \propto \mu\\) | 1/2 | \\(\sqrt{y}\\), o \\(\sqrt{y + 3/8}\\) si hay ceros |
| Desviación estándar proporcional a la media | \\(\sigma \propto \mu\\) | 1 | \\(\ln y\\) |
| Varianza proporcional a \\(\mu^4\\) | \\(\sigma \propto \mu^2\\) | 2 | \\(1/y\\) |
| Proporciones binomiales | \\(\sigma^2 \propto \mu(1-\mu)\\) | | \\(\arcsin\sqrt{y}\\) |

El exponente \\(\alpha\\) se puede estimar con los datos: como \\(\ln\sigma\_i \approx \text{cte} + \alpha\ln\mu\_i\\), la pendiente de la recta de \\(\ln s\_i\\) contra \\(\ln\bar{y}\_i\\) es un estimador de \\(\alpha\\).

## 2.3.7 Transformación de Box y Cox

Box y Cox (1964) propusieron elegir la potencia con los datos mismos, dentro de la familia

\\[
y^{(\lambda)} =
\begin{cases}
\dfrac{y^{\lambda} - 1}{\lambda\\,\dot{y}^{\lambda-1}}, & \lambda \neq 0,\\\\[2mm]
\dot{y}\ln y, & \lambda = 0,
\end{cases}
\\]

donde \\(\dot{y} = \exp\left(\frac{1}{N}\sum\ln y\_i\right)\\) es la media geométrica de las observaciones, que deben ser positivas. El factor \\(\dot{y}^{\lambda-1}\\) hace que las sumas de cuadrados del error sean comparables entre valores distintos de \\(\lambda\\), y la familia es continua en \\(\lambda = 0\\).

Para cada \\(\lambda\\) se ajusta el modelo del diseño a \\(y^{(\lambda)}\\) y se calcula \\(SC\_E(\lambda)\\). La log-verosimilitud perfilada es, salvo una constante,

\\[
\ell(\lambda) = -\frac{N}{2}\ln\frac{SC\_E(\lambda)}{N},
\\]

de modo que el estimador de máxima verosimilitud \\(\hat{\lambda}\\) minimiza \\(SC\_E(\lambda)\\). Un intervalo de confianza aproximado del 95 % contiene los \\(\lambda\\) con

\\[
\ell(\lambda) \ge \ell(\hat{\lambda}) - \tfrac{1}{2}\chi^2\_{0.05,\\,1} = \ell(\hat{\lambda}) - 1.92.
\\]

En la práctica se elige, dentro del intervalo, un valor fácil de interpretar: 1 (sin transformar), 0.5, 0 o −1.

## 2.3.8 Ejemplo

**Ejemplo 2.2 (Mohos en el almacenamiento).** Se almacena mango deshidratado durante 60 días en cuatro tipos de empaque: charola abierta, bolsa de polietileno, empaque al vacío y atmósfera modificada. Con seis muestras por empaque se cuentan las colonias de mohos y levaduras en una placa (`datos/u2_mohos_empaque.csv`):

| Empaque | Conteos | \\(\bar{y}\_i\\) | \\(s\_i^2\\) |
|---|---|---|---|
| Charola abierta | 87, 80, 73, 75, 101, 79 | 82.50 | 105.50 |
| Bolsa PE | 34, 42, 37, 39, 39, 26 | 36.17 | 31.77 |
| Atmósfera modificada | 10, 11, 14, 13, 19, 18 | 14.17 | 13.37 |
| Vacío | 6, 8, 6, 6, 2, 9 | 6.17 | 5.77 |

Las varianzas acompañan a las medias, como se espera con conteos. Las pruebas sobre los datos originales lo confirman: Levene da \\(p = 0.048\\), Bartlett \\(p = 0.017\\) y Shapiro–Wilk sobre los residuales \\(p = 0.042\\).

La pendiente de \\(\ln s\_i\\) contra \\(\ln\bar{y}\_i\\) es \\(\hat{\alpha} = 0.55\\), lo que sugiere \\(\lambda = 1 - 0.55 \approx 0.5\\). El perfil de Box–Cox da \\(\hat{\lambda} = 0.5\\) con intervalo del 95 % \\([0.30,\ 0.75]\\). El intervalo excluye \\(\lambda = 1\\), de modo que alguna transformación es necesaria, y excluye \\(\lambda = 0\\), de modo que el logaritmo no es adecuado. La raíz cuadrada, que además es la transformación teórica para conteos de Poisson, queda en el centro del intervalo.

| Escala | Levene \\(p\\) | Bartlett \\(p\\) | Shapiro–Wilk \\(p\\) | \\(F\_0\\) |
|---|---|---|---|---|
| Original | 0.048 | 0.017 | 0.042 | 180.2 |
| \\(\sqrt{y}\\) | 0.981 | 0.986 | 0.943 | 187.8 |
| \\(\ln y\\) | 0.192 | 0.009 | 0.002 | 82.1 |

En la escala de la raíz cuadrada los supuestos se cumplen sin reservas, y la Figura 2.4 lo hace visible: en la escala original los residuos forman el embudo de la Sección 2.3.2, estrechos en el empaque al vacío y muy dispersos en la charola abierta; con \\(\sqrt{y}\\) la banda tiene el mismo ancho en los cuatro empaques. El logaritmo corrige de más: ahora son los empaques con pocos mohos los que tienen mayor varianza. En este ejemplo la conclusión principal, que los empaques difieren, no cambia con la escala; lo que sí cambia es la validez de las comparaciones múltiples, que dependen de un \\(CM\_E\\) común.

<figure class="figura">
<img src="../img/unidad2/residuos-mohos-escalas.svg" alt="Dos paneles con los residuos estandarizados del Ejemplo 2.2 contra la media de cada empaque. En la escala original la dispersión crece con la media: los residuos del empaque al vacío están entre −0.7 y 0.5 y los de la charola abierta entre −1.5 y 3. En la escala de la raíz cuadrada los cuatro empaques tienen una dispersión parecida, entre −2 y 2." width="760">
<figcaption><strong>Figura 2.4.</strong> Residuos estandarizados del Ejemplo 2.2 contra los valores ajustados, en la escala original y en la raíz cuadrada. La línea vertical de cada grupo marca su rango. Generada con <code>graficas/u2_residuos_mohos.py</code>.</figcaption>
</figure>

## 2.3.9 Cómo informar los resultados

El análisis se hace en la escala transformada, pero las conclusiones se comunican en la escala original. Las medias de la escala transformada se regresan con la transformación inversa; para la raíz cuadrada, \\(\bar{z}^2\\), que estima la mediana más que la media. En el Ejemplo 2.2 las medias de \\(\sqrt{y}\\) son 9.07, 6.00, 3.74 y 2.43, que corresponden a 82.2, 36.0, 14.0 y 5.9 colonias.

Las transformaciones tienen límites. Cambian la pregunta: un efecto aditivo en la escala de \\(\sqrt{y}\\) es multiplicativo en otra. En los diseños factoriales, además, una interacción puede aparecer o desaparecer al transformar (Sección 4.5.4), de modo que la elección de la escala forma parte del modelo y debe justificarse. Cuando la transformación no resuelve el problema, existen dos alternativas: las pruebas no paramétricas de la Sección 2.3.5 y los modelos lineales generalizados, que modelan directamente los conteos con distribución de Poisson y quedan fuera del alcance de este curso.

> **Actividad 2.3.** (a) Un experimento compara el número de colonias bacterianas en cuatro desinfectantes. Las medias de los tratamientos son 12, 35, 80 y 150 colonias, y las desviaciones estándar 3.1, 6.2, 9.4 y 12.8. ¿Qué supuesto parece violarse? ¿Qué patrón esperaría ver en la gráfica de residuos contra valores ajustados? Calcule el cociente \\(S\_i^2/\bar{Y}\_{i\cdot}\\) para cada tratamiento y comente qué transformación sugiere. (b) Con los datos del Ejemplo 2.2, aplique la transformación \\(\sqrt{y + 3/8}\\) y compare la prueba de Levene con la de \\(\sqrt{y}\\). ¿Cuándo importa la constante 3/8?
