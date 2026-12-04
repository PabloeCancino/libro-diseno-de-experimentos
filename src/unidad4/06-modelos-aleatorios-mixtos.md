# 4.6 Modelos aleatorios y mixtos con dos factores

La Sección 2.6 estudió el modelo con un solo factor aleatorio: la prueba \\(F\\) es la misma que en el modelo fijo y lo que cambia es la hipótesis, que ahora se refiere a un componente de varianza. Con dos factores la situación es distinta, porque la naturaleza de cada factor determina contra qué cuadrado medio se prueba cada efecto.

## 4.6.1 Cuadrados medios esperados

Lo que cambia de un modelo a otro son los cuadrados medios esperados y, con ellos, el denominador correcto de cada prueba \\(F\\). Para el factorial de dos factores con \\(n\\) réplicas:

| Fuente | Ambos fijos | Ambos aleatorios | \\(A\\) fijo, \\(B\\) aleatorio |
|---|---|---|---|
| \\(A\\) | \\(\sigma^2 + bn\frac{\sum\tau\_i^2}{a-1}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + bn\sigma\_\tau^2\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + bn\frac{\sum\tau\_i^2}{a-1}\\) |
| \\(B\\) | \\(\sigma^2 + an\frac{\sum\beta\_j^2}{b-1}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + an\sigma\_\beta^2\\) | \\(\sigma^2 + an\sigma\_\beta^2\\) |
| \\(AB\\) | \\(\sigma^2 + n\frac{\sum\sum(\tau\beta)\_{ij}^2}{(a-1)(b-1)}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2\\) |
| Error | \\(\sigma^2\\) | \\(\sigma^2\\) | \\(\sigma^2\\) |

La columna del modelo mixto corresponde al llamado *modelo restringido*, que impone \\(\sum\_i (\tau\beta)\_{ij} = 0\\) para cada \\(j\\).

La regla para construir cada prueba es buscar como denominador el cuadrado medio cuya esperanza coincide con la del numerador cuando la hipótesis nula es cierta. En el modelo aleatorio, los efectos principales se prueban contra \\(CM\_{AB}\\), no contra \\(CM\_E\\). En el modelo mixto, el factor fijo se prueba contra \\(CM\_{AB}\\) y el aleatorio contra \\(CM\_E\\). Usar \\(CM\_E\\) por costumbre en todos los casos infla la tasa de error tipo I cuando la interacción es grande.

La intuición del modelo mixto es la siguiente: si los operadores son aleatorios y la diferencia entre dos métodos cambia de un operador a otro, la conclusión sobre los métodos debe valer para la población de operadores, y la variación de la diferencia entre operadores (la interacción) es la vara con la que hay que medirla.

## 4.6.2 Estimación de los componentes de varianza

Como en la Sección 2.6.3, los estimadores del método de análisis de varianza se obtienen igualando cada cuadrado medio con su esperanza y resolviendo el sistema. En el modelo con ambos factores aleatorios,

\\[
\hat{\sigma}^2 = CM\_E, \qquad
\hat{\sigma}\_{\tau\beta}^2 = \frac{CM\_{AB} - CM\_E}{n}, \qquad
\hat{\sigma}\_\tau^2 = \frac{CM\_A - CM\_{AB}}{bn}, \qquad
\hat{\sigma}\_\beta^2 = \frac{CM\_B - CM\_{AB}}{an}.
\\]

En el modelo mixto restringido con \\(A\\) fijo y \\(B\\) aleatorio,

\\[
\hat{\sigma}^2 = CM\_E, \qquad
\hat{\sigma}\_{\tau\beta}^2 = \frac{CM\_{AB} - CM\_E}{n}, \qquad
\hat{\sigma}\_\beta^2 = \frac{CM\_B - CM\_E}{an}.
\\]

Todos son insesgados, por la linealidad de la esperanza, y cualquiera puede resultar negativo; la convención es la de la Sección 2.6.3. Una aplicación típica es el estudio de **repetibilidad y reproducibilidad** de un sistema de medición: con piezas y operadores aleatorios, \\(\sigma^2\\) mide la repetibilidad del instrumento y \\(\sigma\_\beta^2 + \sigma\_{\tau\beta}^2\\) la reproducibilidad entre operadores.

Los programas modernos ajustan estos modelos por REML, que en el caso balanceado y con estimaciones positivas reproduce los estimadores anteriores. En el laboratorio de la Sección 2.7.7 se usa `mixedlm` de `statsmodels` para el caso de un factor.

> **Actividad 4.6.** Una empresa quiere saber si tres instrumentos de medición dan resultados comparables cuando los usan sus técnicos. Elige al azar cinco técnicos de los veinte que tiene, y cada técnico mide dos veces la misma pieza con cada instrumento. Indique qué factores son fijos y cuáles aleatorios, escriba la tabla de grados de libertad y diga contra qué cuadrado medio se prueba cada efecto.
