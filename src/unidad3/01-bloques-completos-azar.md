# 3.1 Diseño de bloques completos al azar

## 3.1.1 Motivación

En el Ejemplo 2.1 las 24 charolas de mango se prepararon con fruta de la misma variedad y grosor, y se supuso que eran homogéneas. En la práctica, la fruta llega en **lotes** de distintos huertos y fechas de cosecha, con diferente madurez y contenido de agua. Si los lotes se mezclan al azar entre los métodos, su variación pasa al error experimental y lo infla; si se ignoran por completo, un lote muy húmedo asignado por azar a un solo método puede distorsionar la comparación.

El principio de bloqueo de la Sección 1.5.3 resuelve el problema: con cada lote se preparan cuatro charolas, una para cada método. Las diferencias entre lotes afectan por igual a los cuatro métodos y se pueden separar en el análisis.

**Definición 3.1 (Diseño en bloques completos al azar).** En un *diseño en bloques completos al azar* (DBCA) las unidades experimentales se agrupan en \\(b\\) bloques de \\(k\\) unidades homogéneas. Dentro de cada bloque, los \\(k\\) tratamientos se asignan al azar, uno a cada unidad. El bloque es **completo** porque contiene todos los tratamientos.

La aleatorización es **restringida**: en lugar de una sola permutación de las \\(N = kb\\) unidades, se hacen \\(b\\) permutaciones independientes, una por bloque.

## 3.1.2 Modelo

**Definición 3.2 (Modelo del DBCA).** La observación del tratamiento \\(i\\) en el bloque \\(j\\) se describe mediante

\\[
Y\_{ij} = \mu + \tau\_i + \beta\_j + \varepsilon\_{ij}, \qquad i = 1, \dots, k, \quad j = 1, \dots, b,
\\]

con \\(\sum\_i \tau\_i = 0\\), \\(\sum\_j \beta\_j = 0\\) y errores \\(\varepsilon\_{ij}\\) independientes \\(\mathcal{N}(0, \sigma^2)\\).

El modelo es **aditivo**: supone que el efecto de cada tratamiento es el mismo en todos los bloques. No hay término de interacción porque con una sola observación por celda no habría grados de libertad para estimar el error.

La hipótesis de interés sigue siendo \\(H\_0: \tau\_1 = \cdots = \tau\_k = 0\\). Los bloques no son un factor de estudio: se incluyen para reducir el error, y por eso no suele formularse una prueba formal sobre ellos (Sección 3.1.5).

## 3.1.3 Descomposición de la variabilidad

Con la notación de puntos, \\(\bar{Y}\_{i\cdot}\\) es la media del tratamiento \\(i\\) sobre los \\(b\\) bloques, \\(\bar{Y}\_{\cdot j}\\) la media del bloque \\(j\\) sobre los \\(k\\) tratamientos y \\(\bar{Y}\_{\cdot\cdot}\\) la gran media.

**Teorema 3.1.** En el DBCA,

\\[
SC\_T = SC\_{Trat} + SC\_B + SC\_E,
\\]

donde

\\[
SC\_{Trat} = b\sum\_{i=1}^k (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})^2, \qquad
SC\_B = k\sum\_{j=1}^b (\bar{Y}\_{\cdot j} - \bar{Y}\_{\cdot\cdot})^2, \qquad
SC\_E = \sum\_{i=1}^k\sum\_{j=1}^b (Y\_{ij} - \bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot j} + \bar{Y}\_{\cdot\cdot})^2.
\\]

*Demostración.* Escribimos

\\[
Y\_{ij} - \bar{Y}\_{\cdot\cdot} = (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}) + (\bar{Y}\_{\cdot j} - \bar{Y}\_{\cdot\cdot}) + (Y\_{ij} - \bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot j} + \bar{Y}\_{\cdot\cdot}),
\\]

elevamos al cuadrado y sumamos sobre \\(i\\) y \\(j\\). Los tres productos cruzados se anulan. Por ejemplo,

\\[
\sum\_i\sum\_j (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})(\bar{Y}\_{\cdot j} - \bar{Y}\_{\cdot\cdot}) = \left[\sum\_i (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})\right]\left[\sum\_j (\bar{Y}\_{\cdot j} - \bar{Y}\_{\cdot\cdot})\right] = 0 \cdot 0,
\\]

y para el producto del primer término con el tercero, la suma sobre \\(j\\) del tercer término es \\(Y\_{i\cdot} - b\bar{Y}\_{i\cdot} - b\bar{Y}\_{\cdot\cdot} + b\bar{Y}\_{\cdot\cdot} = 0\\) para cada \\(i\\). El tercer producto es análogo sumando sobre \\(i\\). \\(\blacksquare\\)

Para el cálculo a mano:

\\[
SC\_T = \sum\_i\sum\_j Y\_{ij}^2 - \frac{Y\_{\cdot\cdot}^2}{N}, \qquad
SC\_{Trat} = \frac{1}{b}\sum\_i Y\_{i\cdot}^2 - \frac{Y\_{\cdot\cdot}^2}{N}, \qquad
SC\_B = \frac{1}{k}\sum\_j Y\_{\cdot j}^2 - \frac{Y\_{\cdot\cdot}^2}{N},
\\]

y \\(SC\_E\\) por diferencia. Los grados de libertad son \\(kb - 1 = (k-1) + (b-1) + (k-1)(b-1)\\).

Como en la Unidad 2 se demuestra que \\(\mathbb{E}[CM\_E] = \sigma^2\\) y \\(\mathbb{E}[CM\_{Trat}] = \sigma^2 + b\sum\_i\tau\_i^2/(k-1)\\), y bajo \\(H\_0\\)

\\[
F\_0 = \frac{CM\_{Trat}}{CM\_E} \sim F\_{k-1,\\,(k-1)(b-1)}.
\\]

| Fuente | SC | gl | CM | \\(F\_0\\) |
|---|---|---|---|---|
| Tratamientos | \\(SC\_{Trat}\\) | \\(k - 1\\) | \\(CM\_{Trat}\\) | \\(CM\_{Trat}/CM\_E\\) |
| Bloques | \\(SC\_B\\) | \\(b - 1\\) | \\(CM\_B\\) | |
| Error | \\(SC\_E\\) | \\((k-1)(b-1)\\) | \\(CM\_E\\) | |
| Total | \\(SC\_T\\) | \\(kb - 1\\) | | |

## 3.1.4 Ejemplo

**Ejemplo 3.1 (Deshidratado de mango por lotes).** El laboratorio repite la comparación de los cuatro métodos con fruta de cinco lotes distintos. De cada lote se preparan cuatro charolas, que se asignan al azar a los métodos. La humedad residual (%) fue (`datos/u3_mango_lotes.csv`):

| Método | Lote 1 | Lote 2 | Lote 3 | Lote 4 | Lote 5 | \\(Y\_{i\cdot}\\) | \\(\bar{Y}\_{i\cdot}\\) |
|---|---|---|---|---|---|---|---|
| Solar | 14.6 | 13.6 | 15.0 | 14.4 | 14.4 | 72.0 | 14.40 |
| Convección | 12.4 | 11.8 | 13.3 | 12.2 | 13.0 | 62.7 | 12.54 |
| Túnel | 12.8 | 11.4 | 13.1 | 11.4 | 12.4 | 61.1 | 12.22 |
| Infrarrojo | 10.9 | 10.0 | 11.9 | 10.9 | 10.6 | 54.3 | 10.86 |
| \\(Y\_{\cdot j}\\) | 50.7 | 46.8 | 53.3 | 48.9 | 50.4 | 250.1 | |

Con \\(k = 4\\), \\(b = 5\\), \\(\sum Y\_{ij}^2 = 3166.29\\) y \\(Y\_{\cdot\cdot}^2/N = 250.1^2/20 = 3127.5005\\):

\\[
SC\_T = 38.7895, \qquad
SC\_{Trat} = \frac{72.0^2 + 62.7^2 + 61.1^2 + 54.3^2}{5} - 3127.5005 = 31.8975,
\\]

\\[
SC\_B = \frac{50.7^2 + 46.8^2 + 53.3^2 + 48.9^2 + 50.4^2}{4} - 3127.5005 = 5.7470, \qquad
SC\_E = 1.1450.
\\]

| Fuente | SC | gl | CM | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Método | 31.898 | 3 | 10.633 | 111.43 | \\(< 0.0001\\) |
| Lote | 5.747 | 4 | 1.437 | 15.06 | |
| Error | 1.145 | 12 | 0.0954 | | |
| Total | 38.790 | 19 | | | |

Como \\(F\_0 = 111.43 > F\_{0.05,\\,3,\\,12} = 3.49\\), los métodos difieren. Con la prueba de Tukey, \\(\text{HSD} = q\_{0.05}(4, 12)\sqrt{CM\_E/b} = 4.199\sqrt{0.0954/5} = 0.580\\), y se obtiene la misma agrupación que en la Unidad 2: convección y túnel no difieren (\\(|12.54 - 12.22| = 0.32\\)), todos los demás pares sí.

## 3.1.5 ¿Valió la pena bloquear?

Si se hubieran ignorado los lotes y se analizaran los mismos datos como un DCA, la suma de cuadrados de los lotes pasaría al error:

| Análisis | \\(SC\_E\\) | gl | \\(CM\_E\\) | \\(F\_0\\) (método) |
|---|---|---|---|---|
| DBCA | 1.145 | 12 | 0.0954 | 111.4 |
| Como DCA | 6.892 | 16 | 0.4308 | 24.7 |

El bloqueo redujo el cuadrado medio del error a menos de la cuarta parte. Una medida usual de esa ganancia es la **eficiencia relativa** del DBCA respecto del DCA,

\\[
ER = \frac{(b-1)\\,CM\_B + b(k-1)\\,CM\_E}{(kb-1)\\,CM\_E},
\\]

que estima cuántas veces más réplicas necesitaría un DCA para lograr la misma precisión. En el ejemplo,

\\[
ER = \frac{4(1.437) + 5(3)(0.0954)}{19(0.0954)} = 3.96,
\\]

de modo que un DCA habría necesitado cerca de cuatro veces más charolas.

La Figura 3.1 muestra de dónde viene la ganancia. Analizados como DCA, los residuos de un mismo lote se agrupan: los del lote 2 quedan todos por debajo de cero y los del lote 3 todos por encima, porque la diferencia entre lotes se quedó en el error. Al restar el efecto de cada lote, los residuos del DBCA se reparten alrededor de cero sin ese patrón y su dispersión se reduce.

<figure class="figura">
<img src="../img/unidad3/bloqueo-residuos.svg" alt="Dos columnas de 20 residuos coloreados por lote. Como DCA, con cuadrado medio del error 0.4308, los residuos van de −0.86 a 1.04 y se agrupan por lote: el lote 2 entre −0.86 y −0.74, el lote 3 entre 0.6 y 1.04. Como DBCA, con cuadrado medio del error 0.0954, los residuos van de −0.54 a 0.41 y los lotes se mezclan alrededor de cero." width="680">
<figcaption><strong>Figura 3.1.</strong> Residuos del Ejemplo 3.1 analizado como DCA (\(Y_{ij} - \bar{Y}_{i\cdot}\)) y como DBCA (\(Y_{ij} - \bar{Y}_{i\cdot} - \bar{Y}_{\cdot j} + \bar{Y}_{\cdot\cdot}\)). El color indica el lote. Generada con <code>graficas/u3_bloqueo_residuos.py</code>.</figcaption>
</figure>

El cociente \\(CM\_B/CM\_E = 15.06\\) indica que los lotes realmente difieren. Bajo el modelo de la Definición 3.2, con bloques fijos y errores normales, ese cociente tiene distribución \\(F\_{b-1,\,(k-1)(b-1)}\\) cuando los efectos de bloque son nulos, de modo que la prueba existe como prueba del modelo. Lo que la aleatorización no respalda es una lectura causal: los tratamientos se asignaron al azar dentro de cada bloque, pero los lotes no se asignaron al azar a nada, y una diferencia entre ellos puede deberse a cualquier cosa que distinga a un lote de otro. Por eso el cociente se usa sobre todo como indicador de que el bloqueo fue útil.

## 3.1.6 Observaciones

- **Supuestos.** Además de normalidad, varianza constante e independencia, el DBCA supone aditividad. Una gráfica de residuos contra valores ajustados con forma curva, o una gráfica de perfiles por bloque con líneas que se cruzan mucho, sugieren interacción tratamiento × bloque.
- **Bloques como factor aleatorio.** Si los lotes son una muestra de una población de lotes posibles, se pueden modelar como efectos aleatorios (Sección 2.6); para probar los tratamientos el análisis es el mismo.
- **Dato faltante.** Si se pierde una observación, el diseño deja de ser balanceado. Hoy basta ajustar el modelo lineal con los datos disponibles, como se muestra en el laboratorio; los textos clásicos estiman el dato faltante con una fórmula que minimiza \\(SC\_E\\).

> **Actividad 3.1.** Construya la gráfica de perfiles del Ejemplo 3.1: en el eje horizontal los lotes, en el vertical la humedad, una línea por método. ¿Las líneas son aproximadamente paralelas? ¿Qué indicaría lo contrario?
