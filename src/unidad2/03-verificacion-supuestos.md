# 2.3 Verificación de los supuestos del modelo

La validez de la prueba \\(F\\) y de las comparaciones múltiples descansa en los supuestos del modelo de la Definición 2.2: los errores \\(\varepsilon\_{ij}\\) son **independientes**, tienen **distribución normal** con media cero y tienen **varianza constante** \\(\sigma^2\\) en todos los tratamientos. Como los errores no se observan, los supuestos se verifican a través de sus estimadores, los residuos.

**Definición 2.7 (Residuo).** El *residuo* de la observación \\(Y\_{ij}\\) es \\(e\_{ij} = Y\_{ij} - \hat{Y}\_{ij}\\), donde \\(\hat{Y}\_{ij} = \hat{\mu} + \hat{\tau}\_i = \bar{Y}\_{i\cdot}\\) es el valor ajustado. En el DCA, \\(e\_{ij} = Y\_{ij} - \bar{Y}\_{i\cdot}\\).

Los residuos suman cero dentro de cada tratamiento y \\(\sum\_i\sum\_j e\_{ij}^2 = SC\_E\\). Conviene trabajar también con los **residuos estandarizados** \\(d\_{ij} = e\_{ij}/\sqrt{CM\_E}\\); si el modelo es correcto, aproximadamente el 95 % de ellos cae en \\([-2, 2]\\) y valores fuera de \\([-3, 3]\\) señalan posibles datos atípicos. Como \\(\text{Var}(e\_{ij}) = \sigma^2(1 - 1/n\_i)\\), una versión más precisa son los **residuos estudentizados** \\(r\_{ij} = e\_{ij}/\sqrt{CM\_E(1 - 1/n\_i)}\\); con \\(n\_i = 6\\) el factor de corrección es \\(\sqrt{5/6} \approx 0.91\\), y la diferencia solo importa con pocas réplicas.

La verificación combina **gráficas**, que muestran el tipo de desviación, y **pruebas formales**, que cuantifican la evidencia. Las gráficas son la herramienta principal; las pruebas complementan.

## 2.3.1 Normalidad

**Gráfica de probabilidad normal (Q-Q).** Se ordenan los residuos \\(e\_{(1)} \le \cdots \le e\_{(N)}\\) y se grafican contra los cuantiles teóricos \\(z\_{(m)} = \Phi^{-1}\\!\left(\frac{m - 0.5}{N}\right)\\). Si los errores son normales, los puntos se alinean aproximadamente sobre una recta. Una curvatura en forma de S indica colas más ligeras o más pesadas que la normal; una curvatura en un solo sentido indica asimetría.

**Prueba de Shapiro-Wilk.** Prueba \\(H\_0\\): los datos provienen de una distribución normal. Su estadístico \\(W\\) toma valores en \\((0, 1]\\) y valores cercanos a 1 son compatibles con la normalidad. Es una de las pruebas de normalidad más potentes para muestras pequeñas y medianas.

El ANOVA es **robusto** a desviaciones moderadas de la normalidad, sobre todo en diseños balanceados, porque las medias de los tratamientos tienden a la normalidad por el teorema del límite central. Las desviaciones que más preocupan son la asimetría fuerte y los datos atípicos.

## 2.3.2 Varianza constante

**Gráfica de residuos contra valores ajustados.** Se grafican \\(e\_{ij}\\) contra \\(\bar{Y}\_{i\cdot}\\). Si la varianza es constante, los puntos forman una banda horizontal de ancho uniforme. Una forma de embudo, en la que la dispersión crece con la media, es el patrón más común de heterocedasticidad y suele corregirse con una transformación (Sección 4.5).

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

Ninguna prueba rechaza su hipótesis nula al 5 %. Junto con las gráficas del laboratorio (Sección 2.5), concluimos que el modelo es adecuado y que las conclusiones de las Secciones 2.1 y 2.2 son confiables.

## 2.3.5 ¿Qué hacer si los supuestos no se cumplen?

- **Varianza no constante:** transformar la respuesta (logaritmo, raíz cuadrada, arcoseno), como se estudia en la Sección 4.5, o usar la prueba de Welch para medias con varianzas desiguales.
- **Falta de normalidad fuerte:** transformar, o usar una prueba no paramétrica como la de **Kruskal-Wallis**, que compara los rangos de las observaciones en lugar de sus valores. Para el Ejemplo 2.1 da \\(H = 19.55\\) con valor \\(p = 0.0002\\), la misma conclusión que el ANOVA.
- **Dependencia:** si se debe a una variable identificable (día, turno, operador), incorporarla como bloque en un nuevo experimento (Unidad 3).
- **Datos atípicos:** investigar la causa en la bitácora. Solo se elimina un dato si hay una razón documentada independiente de su valor, y el análisis se reporta con y sin él.

> **Actividad 2.3.** Un experimento compara el número de colonias bacterianas en cuatro desinfectantes. Las medias de los tratamientos son 12, 35, 80 y 150 colonias, y las desviaciones estándar 3.1, 6.2, 9.4 y 12.8. ¿Qué supuesto parece violarse? ¿Qué patrón esperaría ver en la gráfica de residuos contra valores ajustados? Calcule el cociente \\(S\_i^2/\bar{Y}\_{i\cdot}\\) para cada tratamiento y comente qué transformación sugiere.
