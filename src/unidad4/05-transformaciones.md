# 4.5 Transformaciones de la variable de respuesta

## 4.5.1 Cuando la varianza depende de la media

El análisis de varianza supone varianza constante. Hay respuestas para las que ese supuesto falla de manera sistemática: en los conteos de colonias, de defectos o de insectos, la varianza crece con la media; en las proporciones, la varianza es máxima cerca de 0.5 y pequeña cerca de 0 y de 1; en tiempos y concentraciones que varían en órdenes de magnitud, la desviación estándar suele ser proporcional a la media. En estos casos una **transformación** de la respuesta puede estabilizar la varianza y, con frecuencia, acercar los residuales a la normalidad.

**Proposición 4.2 (Método delta).** Sea \\(Y\\) una variable con media \\(\mu\\) y varianza \\(\sigma^2(\mu)\\), y \\(h\\) una función derivable. Si \\(\sigma(\mu)\\) es pequeña respecto de la escala en que \\(h\\) cambia de curvatura, entonces

\\[
\operatorname{Var}[h(Y)] \approx [h'(\mu)]^2\\,\sigma^2(\mu).
\\]

*Demostración (heurística).* El desarrollo de Taylor de primer orden alrededor de \\(\mu\\) da \\(h(Y) \approx h(\mu) + h'(\mu)(Y - \mu)\\). La varianza del lado derecho es \\([h'(\mu)]^2\operatorname{Var}(Y)\\). \\(\blacksquare\\)

**Corolario 4.2.** Si \\(\sigma(\mu) \propto \mu^{\alpha}\\), la transformación \\(h(y) = y^{1-\alpha}\\) (o \\(h(y) = \ln y\\) cuando \\(\alpha = 1\\)) produce varianza aproximadamente constante.

*Demostración.* Con \\(h(y) = y^{\lambda}\\) se tiene \\(h'(\mu) = \lambda\mu^{\lambda-1}\\) y, por la Proposición 4.2, la desviación estándar de \\(h(Y)\\) es aproximadamente proporcional a \\(\mu^{\lambda-1}\mu^{\alpha} = \mu^{\lambda - 1 + \alpha}\\), que no depende de \\(\mu\\) cuando \\(\lambda = 1 - \alpha\\). Para \\(\alpha = 1\\), \\(h(y) = \ln y\\) da \\(h'(\mu)\sigma(\mu) \propto \mu^{-1}\mu = 1\\). \\(\blacksquare\\)

Las transformaciones más usadas son:

| Tipo de respuesta | Relación | \\(\alpha\\) | Transformación |
|---|---|---|---|
| Conteos (Poisson) | \\(\sigma^2 \propto \mu\\) | 1/2 | \\(\sqrt{y}\\), o \\(\sqrt{y + 3/8}\\) si hay ceros |
| Desviación estándar proporcional a la media | \\(\sigma \propto \mu\\) | 1 | \\(\ln y\\) |
| Varianza proporcional a \\(\mu^4\\) | \\(\sigma \propto \mu^2\\) | 2 | \\(1/y\\) |
| Proporciones binomiales | \\(\sigma^2 \propto \mu(1-\mu)\\) | | \\(\arcsin\sqrt{y}\\) |

El exponente \\(\alpha\\) se puede estimar con los datos: como \\(\ln\sigma\_i \approx \text{cte} + \alpha\ln\mu\_i\\), la pendiente de la recta de \\(\ln s\_i\\) contra \\(\ln\bar{y}\_i\\) es un estimador de \\(\alpha\\).

## 4.5.2 Transformación de Box y Cox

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

## 4.5.3 Ejemplo

**Ejemplo 4.5 (Mohos en el almacenamiento).** Se almacena mango deshidratado durante 60 días en cuatro tipos de empaque: charola abierta, bolsa de polietileno, empaque al vacío y atmósfera modificada. Con seis muestras por empaque se cuentan las colonias de mohos y levaduras en una placa (`datos/u4_mohos_empaque.csv`):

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

En la escala de la raíz cuadrada los supuestos se cumplen sin reservas. El logaritmo corrige de más: ahora son los empaques con pocos mohos los que tienen mayor varianza. En este ejemplo la conclusión principal, que los empaques difieren, no cambia con la escala; lo que sí cambia es la validez de las comparaciones múltiples, que dependen de un \\(CM\_E\\) común.

## 4.5.4 Cómo informar los resultados

El análisis se hace en la escala transformada, pero las conclusiones se comunican en la escala original. Las medias de la escala transformada se regresan con la transformación inversa; para la raíz cuadrada, \\(\bar{z}^2\\), que estima la mediana más que la media. En el Ejemplo 4.5 las medias de \\(\sqrt{y}\\) son 9.07, 6.00, 3.74 y 2.43, que corresponden a 82.2, 36.0, 14.0 y 5.9 colonias.

Las transformaciones tienen límites. Cambian la pregunta: un efecto aditivo en la escala de \\(\sqrt{y}\\) es multiplicativo en otra. Además, una interacción puede aparecer o desaparecer al transformar, de modo que la elección de la escala forma parte del modelo y debe justificarse. Cuando la transformación no resuelve el problema, existen dos alternativas: las pruebas no paramétricas de la Sección 2.3 y los modelos lineales generalizados, que modelan directamente los conteos con distribución de Poisson y quedan fuera del alcance de este curso.

> **Actividad 4.5.** Con los datos del Ejemplo 4.5, aplique la transformación \\(\sqrt{y + 3/8}\\) y compare la prueba de Levene con la de \\(\sqrt{y}\\). ¿Cuándo importa la constante 3/8?
