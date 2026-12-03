# 4.7 Modelos con efectos aleatorios

## 4.7.1 Factores fijos y factores aleatorios

Hasta ahora los niveles de cada factor se eligieron deliberadamente y las conclusiones se refieren solo a ellos: los cuatro métodos de secado, las tres temperaturas. Un factor así es **fijo**. En otros problemas los niveles que se observan son una muestra aleatoria de una población grande de niveles posibles, y el interés está en esa población. Si se eligen al azar seis lotes de fruta de los que llegan a la planta en una temporada, a nadie le interesan esos seis lotes en particular; interesa saber cuánto varían los lotes en general. Un factor así es **aleatorio**.

La distinción depende del objetivo del estudio y del modo en que se eligieron los niveles, no del factor en sí. Los operadores de una planta pueden ser un factor fijo si se quiere saber cuál de los tres operadores actuales necesita capacitación, y aleatorio si se quiere saber cuánta variabilidad introducen los operadores en general.

## 4.7.2 Modelo de un factor aleatorio

**Definición 4.5 (Modelo de efectos aleatorios).** Se eligen al azar \\(a\\) niveles de un factor y se toman \\(n\\) observaciones en cada uno. El modelo es

\\[
Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}, \qquad i = 1, \dots, a, \quad j = 1, \dots, n,
\\]

donde \\(\tau\_i \sim \mathcal{N}(0, \sigma\_\tau^2)\\) y \\(\varepsilon\_{ij} \sim \mathcal{N}(0, \sigma^2)\\) son todas independientes.

La varianza de una observación es \\(\operatorname{Var}(Y\_{ij}) = \sigma\_\tau^2 + \sigma^2\\). Por eso a \\(\sigma\_\tau^2\\) y \\(\sigma^2\\) se les llama **componentes de varianza**. Dos observaciones del mismo nivel ya no son independientes: \\(\operatorname{Cov}(Y\_{ij}, Y\_{ij'}) = \sigma\_\tau^2\\) para \\(j \neq j'\\).

La hipótesis de interés se refiere a la población de niveles:

\\[
H\_0: \sigma\_\tau^2 = 0 \qquad \text{contra} \qquad H\_1: \sigma\_\tau^2 > 0.
\\]

**Teorema 4.3.** En el modelo de efectos aleatorios con diseño balanceado,

\\[
\mathbb{E}[CM\_{Trat}] = \sigma^2 + n\sigma\_\tau^2, \qquad \mathbb{E}[CM\_E] = \sigma^2,
\\]

y

\\[
\frac{CM\_{Trat}/CM\_E}{(\sigma^2 + n\sigma\_\tau^2)/\sigma^2} \sim F\_{a-1,\\,a(n-1)}.
\\]

*Demostración.* Las medias \\(\bar{Y}\_{i\cdot} = \mu + \tau\_i + \bar{\varepsilon}\_{i\cdot}\\) son independientes, con distribución \\(\mathcal{N}(\mu, \sigma\_\tau^2 + \sigma^2/n)\\). Entonces \\(\sum\_i (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})^2/(\sigma\_\tau^2 + \sigma^2/n) \sim \chi^2\_{a-1}\\), y como \\(SC\_{Trat} = n\sum\_i (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})^2\\),

\\[
\frac{SC\_{Trat}}{\sigma^2 + n\sigma\_\tau^2} \sim \chi^2\_{a-1},
\\]

de donde \\(\mathbb{E}[CM\_{Trat}] = \sigma^2 + n\sigma\_\tau^2\\). Dentro de cada nivel, \\(\tau\_i\\) se cancela en \\(Y\_{ij} - \bar{Y}\_{i\cdot}\\), así que \\(SC\_E/\sigma^2 \sim \chi^2\_{a(n-1)}\\) igual que en el modelo fijo. Las dos sumas son independientes porque las medias y las desviaciones respecto de la media de una muestra normal lo son. El cociente de las dos variables \\(\chi^2\\) divididas entre sus grados de libertad da el resultado. \\(\blacksquare\\)

Bajo \\(H\_0\\), el estadístico \\(F\_0 = CM\_{Trat}/CM\_E\\) tiene distribución \\(F\_{a-1,\\,a(n-1)}\\): **la prueba es la misma que en el modelo fijo**, aunque la hipótesis y la interpretación cambian.

## 4.7.3 Estimación de los componentes de varianza

Igualando los cuadrados medios con sus esperanzas se obtienen los **estimadores por el método de análisis de varianza**:

\\[
\hat{\sigma}^2 = CM\_E, \qquad \hat{\sigma}\_\tau^2 = \frac{CM\_{Trat} - CM\_E}{n}.
\\]

Ambos son insesgados. El segundo puede resultar negativo cuando \\(CM\_{Trat} < CM\_E\\); en ese caso se reporta \\(\hat{\sigma}\_\tau^2 = 0\\), o se usa el método de **máxima verosimilitud restringida** (REML), que respeta la restricción \\(\sigma\_\tau^2 \ge 0\\) y coincide con el método de ANOVA en diseños balanceados cuando la estimación es positiva.

**Definición 4.6 (Correlación intraclase).** La proporción de la varianza total debida al factor aleatorio,

\\[
\rho = \frac{\sigma\_\tau^2}{\sigma\_\tau^2 + \sigma^2},
\\]

es la **correlación intraclase**: la correlación entre dos observaciones del mismo nivel.

**Proposición 4.3.** Un intervalo de confianza de nivel \\(1 - \alpha\\) para \\(\rho\\) es

\\[
\left[\frac{L}{1 + L},\ \frac{U}{1 + U}\right], \qquad
L = \frac{1}{n}\left(\frac{F\_0}{F\_{\alpha/2,\\,a-1,\\,a(n-1)}} - 1\right), \qquad
U = \frac{1}{n}\left(\frac{F\_0}{F\_{1-\alpha/2,\\,a-1,\\,a(n-1)}} - 1\right),
\\]

donde \\(F\_{\alpha/2,\\,\nu\_1,\\,\nu\_2}\\) denota el cuantil superior \\(\alpha/2\\). Si \\(L\\) o \\(U\\) resultan negativos, lo que ocurre cuando \\(F\_0\\) es pequeño, se reemplazan por cero, porque \\(\sigma\_\tau^2/\sigma^2\\) no puede ser negativo; el intervalo para \\(\rho\\) queda así dentro de \\([0, 1)\\).

*Demostración.* Por el Teorema 4.3, con \\(\theta = \sigma\_\tau^2/\sigma^2\\), la variable \\(F\_0/(1 + n\theta)\\) tiene distribución \\(F\_{a-1,\\,a(n-1)}\\). Entonces

\\[
\mathbb{P}\left(F\_{1-\alpha/2} \le \frac{F\_0}{1 + n\theta} \le F\_{\alpha/2}\right) = 1 - \alpha,
\\]

y al despejar \\(\theta\\) se obtiene \\(L \le \theta \le U\\). Como \\(\rho = \theta/(1 + \theta)\\) es creciente en \\(\theta\\), el intervalo se traslada a \\(\rho\\). \\(\blacksquare\\)

## 4.7.4 Ejemplo

**Ejemplo 4.7 (Variación entre lotes).** La planta recibe mango de muchos productores. Para saber qué parte de la variación en el contenido de azúcar se debe a los lotes, se eligen al azar seis lotes de la temporada y de cada uno se miden los grados Brix de cuatro frutos (`datos/u4_brix_lotes.csv`):

| Lote | Brix | Media |
|---|---|---|
| 1 | 14.7, 15.2, 15.5, 15.8 | 15.30 |
| 2 | 15.9, 15.7, 16.4, 16.8 | 16.20 |
| 3 | 15.7, 15.8, 17.0, 16.3 | 16.20 |
| 4 | 14.4, 13.9, 14.2, 14.2 | 14.18 |
| 5 | 15.6, 15.3, 15.1, 15.5 | 15.38 |
| 6 | 16.0, 16.6, 16.3, 16.7 | 16.40 |

| Fuente | SC | gl | CM | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Lotes | 14.123 | 5 | 2.8247 | 16.75 | \\(< 0.0001\\) |
| Error | 3.035 | 18 | 0.1686 | | |
| Total | 17.158 | 23 | | | |

Se rechaza \\(H\_0: \sigma\_\tau^2 = 0\\). Las estimaciones son

\\[
\hat{\sigma}^2 = 0.1686, \qquad \hat{\sigma}\_\tau^2 = \frac{2.8247 - 0.1686}{4} = 0.6640, \qquad \hat{\rho} = \frac{0.6640}{0.6640 + 0.1686} = 0.797.
\\]

Con \\(F\_{0.025,\\,5,\\,18} = 3.382\\) y \\(F\_{0.975,\\,5,\\,18} = 0.157\\) se obtiene \\(L = 0.988\\) y \\(U = 26.39\\), y el intervalo del 95 % para \\(\rho\\) es \\([0.497,\ 0.963]\\).

Cerca del 80 % de la variación del contenido de azúcar se debe a diferencias entre lotes, y solo el 20 % a diferencias entre frutos de un mismo lote. La consecuencia práctica es que, para controlar la calidad del producto final, conviene clasificar la fruta por lote al recibirla, más que aumentar el muestreo dentro de cada lote. El intervalo es amplio porque se observaron solo seis lotes: los componentes de varianza requieren muchos niveles del factor aleatorio para estimarse con precisión.

La gran media \\(\hat{\mu} = 15.61\\) tiene error estándar \\(\sqrt{CM\_{Trat}/(an)} = \sqrt{2.8247/24} = 0.343\\), y no \\(\sqrt{CM\_E/(an)}\\), porque los seis lotes son una muestra de la población de lotes.

## 4.7.5 Dos factores: modelos aleatorio y mixto

Cuando hay dos factores, cada uno puede ser fijo o aleatorio. Lo que cambia son los cuadrados medios esperados y, con ellos, el denominador correcto de cada prueba \\(F\\). Para el factorial de dos factores con \\(n\\) réplicas:

| Fuente | Ambos fijos | Ambos aleatorios | \\(A\\) fijo, \\(B\\) aleatorio |
|---|---|---|---|
| \\(A\\) | \\(\sigma^2 + bn\frac{\sum\tau\_i^2}{a-1}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + bn\sigma\_\tau^2\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + bn\frac{\sum\tau\_i^2}{a-1}\\) |
| \\(B\\) | \\(\sigma^2 + an\frac{\sum\beta\_j^2}{b-1}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2 + an\sigma\_\beta^2\\) | \\(\sigma^2 + an\sigma\_\beta^2\\) |
| \\(AB\\) | \\(\sigma^2 + n\frac{\sum\sum(\tau\beta)\_{ij}^2}{(a-1)(b-1)}\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2\\) | \\(\sigma^2 + n\sigma\_{\tau\beta}^2\\) |
| Error | \\(\sigma^2\\) | \\(\sigma^2\\) | \\(\sigma^2\\) |

La columna del modelo mixto corresponde al llamado *modelo restringido*, que impone \\(\sum\_i (\tau\beta)\_{ij} = 0\\) para cada \\(j\\).

La regla para construir cada prueba es buscar como denominador el cuadrado medio cuya esperanza coincide con la del numerador cuando la hipótesis nula es cierta. En el modelo aleatorio, los efectos principales se prueban contra \\(CM\_{AB}\\), no contra \\(CM\_E\\). En el modelo mixto, el factor fijo se prueba contra \\(CM\_{AB}\\) y el aleatorio contra \\(CM\_E\\). Usar \\(CM\_E\\) por costumbre en todos los casos infla la tasa de error tipo I cuando la interacción es grande.

La intuición del modelo mixto es la siguiente: si los operadores son aleatorios y la diferencia entre dos métodos cambia de un operador a otro, la conclusión sobre los métodos debe valer para la población de operadores, y la variación de la diferencia entre operadores (la interacción) es la vara con la que hay que medirla.

Los programas modernos ajustan estos modelos por REML. En la Sección 4.8 se usa `mixedlm` de `statsmodels`, que en el caso balanceado reproduce los estimadores del método de ANOVA.

> **Actividad 4.7.** Una empresa quiere saber si tres instrumentos de medición dan resultados comparables cuando los usan sus técnicos. Elige al azar cinco técnicos de los veinte que tiene, y cada técnico mide dos veces la misma pieza con cada instrumento. Indique qué factores son fijos y cuáles aleatorios, escriba la tabla de grados de libertad y diga contra qué cuadrado medio se prueba cada efecto.
