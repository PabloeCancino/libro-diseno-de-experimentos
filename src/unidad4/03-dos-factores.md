# 4.3 Diseño factorial con dos factores

## 4.3.1 Modelo

Sea \\(A\\) un factor con \\(a\\) niveles y \\(B\\) un factor con \\(b\\) niveles. Cada una de las \\(ab\\) combinaciones se corre \\(n\\) veces, y las \\(N = abn\\) corridas se ejecutan en orden completamente aleatorio.

**Definición 4.4 (Modelo de efectos fijos con dos factores).** La \\(k\\)-ésima observación del tratamiento formado por el nivel \\(i\\) de \\(A\\) y el nivel \\(j\\) de \\(B\\) se describe mediante

\\[
Y\_{ijk} = \mu + \tau\_i + \beta\_j + (\tau\beta)\_{ij} + \varepsilon\_{ijk}, \qquad
i = 1, \dots, a, \quad j = 1, \dots, b, \quad k = 1, \dots, n,
\\]

con las restricciones

\\[
\sum\_i \tau\_i = 0, \qquad \sum\_j \beta\_j = 0, \qquad \sum\_i (\tau\beta)\_{ij} = 0 \ \text{para cada } j, \qquad \sum\_j (\tau\beta)\_{ij} = 0 \ \text{para cada } i,
\\]

y errores \\(\varepsilon\_{ijk}\\) independientes \\(\mathcal{N}(0, \sigma^2)\\).

Aquí \\(\tau\_i\\) es el efecto del nivel \\(i\\) de \\(A\\), \\(\beta\_j\\) el del nivel \\(j\\) de \\(B\\) y \\((\tau\beta)\_{ij}\\) la interacción: la parte de la media de la celda \\(\mu\_{ij}\\) que no se explica sumando los dos efectos principales,

\\[
(\tau\beta)\_{ij} = \mu\_{ij} - \mu - \tau\_i - \beta\_j.
\\]

Se prueban tres hipótesis:

\\[
H\_0^{A}: \tau\_1 = \cdots = \tau\_a = 0, \qquad
H\_0^{B}: \beta\_1 = \cdots = \beta\_b = 0, \qquad
H\_0^{AB}: (\tau\beta)\_{ij} = 0 \ \text{para todo } i, j.
\\]

## 4.3.2 Descomposición de la variabilidad

Con la notación de puntos, \\(\bar{Y}\_{i\cdot\cdot}\\) es la media del nivel \\(i\\) de \\(A\\) (sobre \\(bn\\) observaciones), \\(\bar{Y}\_{\cdot j\cdot}\\) la del nivel \\(j\\) de \\(B\\) (sobre \\(an\\)), \\(\bar{Y}\_{ij\cdot}\\) la de la celda \\((i, j)\\) (sobre \\(n\\)) y \\(\bar{Y}\_{\cdot\cdot\cdot}\\) la gran media.

**Teorema 4.1.** En el factorial de dos factores con \\(n\\) réplicas,

\\[
SC\_T = SC\_A + SC\_B + SC\_{AB} + SC\_E,
\\]

donde

\\[
SC\_A = bn\sum\_{i} (\bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot\cdot\cdot})^2, \qquad
SC\_B = an\sum\_{j} (\bar{Y}\_{\cdot j\cdot} - \bar{Y}\_{\cdot\cdot\cdot})^2,
\\]

\\[
SC\_{AB} = n\sum\_{i}\sum\_{j} (\bar{Y}\_{ij\cdot} - \bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot j\cdot} + \bar{Y}\_{\cdot\cdot\cdot})^2, \qquad
SC\_E = \sum\_{i}\sum\_{j}\sum\_{k} (Y\_{ijk} - \bar{Y}\_{ij\cdot})^2.
\\]

*Demostración.* Se parte de la identidad

\\[
Y\_{ijk} - \bar{Y}\_{\cdot\cdot\cdot} = (\bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot\cdot\cdot}) + (\bar{Y}\_{\cdot j\cdot} - \bar{Y}\_{\cdot\cdot\cdot}) + (\bar{Y}\_{ij\cdot} - \bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot j\cdot} + \bar{Y}\_{\cdot\cdot\cdot}) + (Y\_{ijk} - \bar{Y}\_{ij\cdot}).
\\]

Al elevar al cuadrado y sumar sobre \\(i, j, k\\) aparecen seis productos cruzados. Los que contienen el último término se anulan porque \\(\sum\_k (Y\_{ijk} - \bar{Y}\_{ij\cdot}) = 0\\) para cada celda, y los otros tres factores no dependen de \\(k\\). El producto de los dos primeros términos se anula por el mismo argumento del Teorema 3.1. Para el producto del primero con el tercero, al sumar sobre \\(j\\) el tercer término vale

\\[
\sum\_j (\bar{Y}\_{ij\cdot} - \bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot j\cdot} + \bar{Y}\_{\cdot\cdot\cdot}) = b\bar{Y}\_{i\cdot\cdot} - b\bar{Y}\_{i\cdot\cdot} - b\bar{Y}\_{\cdot\cdot\cdot} + b\bar{Y}\_{\cdot\cdot\cdot} = 0,
\\]

y el producto del segundo con el tercero se anula sumando sobre \\(i\\). \\(\blacksquare\\)

Los grados de libertad se descomponen como \\(abn - 1 = (a-1) + (b-1) + (a-1)(b-1) + ab(n-1)\\). Para el cálculo a mano, con \\(Y\_{i\cdot\cdot}\\), \\(Y\_{\cdot j\cdot}\\), \\(Y\_{ij\cdot}\\) y \\(Y\_{\cdot\cdot\cdot}\\) los totales correspondientes:

\\[
SC\_T = \sum\_{i}\sum\_{j}\sum\_{k} Y\_{ijk}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{N}, \qquad
SC\_A = \frac{1}{bn}\sum\_i Y\_{i\cdot\cdot}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{N}, \qquad
SC\_B = \frac{1}{an}\sum\_j Y\_{\cdot j\cdot}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{N},
\\]

\\[
SC\_{\text{Subtot}} = \frac{1}{n}\sum\_i\sum\_j Y\_{ij\cdot}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{N}, \qquad
SC\_{AB} = SC\_{\text{Subtot}} - SC\_A - SC\_B, \qquad
SC\_E = SC\_T - SC\_{\text{Subtot}}.
\\]

## 4.3.3 Valores esperados y pruebas F

**Teorema 4.2.** En el modelo de efectos fijos,

\\[
\mathbb{E}[CM\_A] = \sigma^2 + \frac{bn\sum\_i \tau\_i^2}{a-1}, \qquad
\mathbb{E}[CM\_B] = \sigma^2 + \frac{an\sum\_j \beta\_j^2}{b-1},
\\]

\\[
\mathbb{E}[CM\_{AB}] = \sigma^2 + \frac{n\sum\_i\sum\_j (\tau\beta)\_{ij}^2}{(a-1)(b-1)}, \qquad
\mathbb{E}[CM\_E] = \sigma^2.
\\]

*Demostración (para \\(CM\_A\\) y \\(CM\_E\\)).* Bajo el modelo, \\(\bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot\cdot\cdot} = \tau\_i + (\bar{\varepsilon}\_{i\cdot\cdot} - \bar{\varepsilon}\_{\cdot\cdot\cdot})\\), porque las restricciones eliminan los demás términos al promediar. Como en la demostración del Teorema 2.2, \\(\mathbb{E}\left[\sum\_i (\bar{\varepsilon}\_{i\cdot\cdot} - \bar{\varepsilon}\_{\cdot\cdot\cdot})^2\right] = (a-1)\sigma^2/(bn)\\) y el producto cruzado tiene esperanza cero, de modo que \\(\mathbb{E}[SC\_A] = bn\sum\_i\tau\_i^2 + (a-1)\sigma^2\\). Para el error, dentro de cada celda \\(\sum\_k (Y\_{ijk} - \bar{Y}\_{ij\cdot})^2/\sigma^2 \sim \chi^2\_{n-1}\\), y las \\(ab\\) celdas son independientes, de modo que \\(SC\_E/\sigma^2 \sim \chi^2\_{ab(n-1)}\\). Las otras dos esperanzas se obtienen igual. \\(\blacksquare\\)

Cada cuadrado medio estima \\(\sigma^2\\) cuando su hipótesis nula es cierta, y algo mayor cuando es falsa. Las tres pruebas usan el mismo denominador:

| Fuente | SC | gl | CM | \\(F\_0\\) |
|---|---|---|---|---|
| \\(A\\) | \\(SC\_A\\) | \\(a - 1\\) | \\(CM\_A\\) | \\(CM\_A/CM\_E\\) |
| \\(B\\) | \\(SC\_B\\) | \\(b - 1\\) | \\(CM\_B\\) | \\(CM\_B/CM\_E\\) |
| \\(AB\\) | \\(SC\_{AB}\\) | \\((a-1)(b-1)\\) | \\(CM\_{AB}\\) | \\(CM\_{AB}/CM\_E\\) |
| Error | \\(SC\_E\\) | \\(ab(n-1)\\) | \\(CM\_E\\) | |
| Total | \\(SC\_T\\) | \\(abn - 1\\) | | |

**El orden de lectura importa.** La primera fila que se examina es la de la interacción. Si \\(AB\\) es significativa, los efectos principales describen promedios sobre condiciones en las que el factor actúa de modos distintos, y la interpretación se hace con las medias de las celdas. Si \\(AB\\) no es significativa, los efectos principales se interpretan directamente.

## 4.3.4 Ejemplo

**Ejemplo 4.3 (Vitamina C en mango deshidratado).** Para estudiar la retención de vitamina C se cruzan tres temperaturas del aire de secado (55, 65 y 75 °C) con dos grosores de rebanada (3 y 5 mm). Cada combinación se corre tres veces, en orden aleatorio, y se mide el porcentaje de vitamina C retenido respecto de la fruta fresca (`datos/u4_vitc_temp_grosor.csv`; la columna `orden` registra el orden en que se ejecutaron las corridas):

| Temperatura | 3 mm | 5 mm | \\(Y\_{i\cdot\cdot}\\) |
|---|---|---|---|
| 55 °C | 77.0, 77.7, 80.7 | 74.4, 74.4, 76.5 | 460.7 |
| 65 °C | 73.1, 69.4, 72.0 | 71.5, 71.8, 68.6 | 426.4 |
| 75 °C | 59.0, 60.2, 57.4 | 69.6, 62.9, 67.8 | 376.9 |
| \\(Y\_{\cdot j\cdot}\\) | 626.5 | 637.5 | 1264.0 |

Los totales de celda son 235.4, 214.5 y 176.6 para 3 mm, y 225.3, 211.9 y 200.3 para 5 mm. Con \\(N = 18\\) y \\(\sum Y\_{ijk}^2 = 89\\,516.38\\):

\\[
\frac{Y\_{\cdot\cdot\cdot}^2}{N} = \frac{1264.0^2}{18} = 88\\,760.889, \qquad SC\_T = 89\\,516.38 - 88\\,760.889 = 755.491,
\\]

\\[
SC\_A = \frac{460.7^2 + 426.4^2 + 376.9^2}{6} - 88\\,760.889 = 591.621, \qquad
SC\_B = \frac{626.5^2 + 637.5^2}{9} - 88\\,760.889 = 6.722,
\\]

\\[
SC\_{\text{Subtot}} = \frac{235.4^2 + 214.5^2 + \cdots + 200.3^2}{3} - 88\\,760.889 = 703.364,
\\]

\\[
SC\_{AB} = 703.364 - 591.621 - 6.722 = 105.021, \qquad SC\_E = 755.491 - 703.364 = 52.127.
\\]

| Fuente | SC | gl | CM | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Temperatura | 591.621 | 2 | 295.811 | 68.10 | \\(< 0.0001\\) |
| Grosor | 6.722 | 1 | 6.722 | 1.55 | 0.237 |
| Interacción | 105.021 | 2 | 52.511 | 12.09 | 0.0013 |
| Error | 52.127 | 12 | 4.344 | | |
| Total | 755.491 | 17 | | | |

Con \\(F\_{0.05,\\,2,\\,12} = 3.89\\) y \\(F\_{0.05,\\,1,\\,12} = 4.75\\), la interacción es significativa. El efecto principal del grosor no lo es, pero esa conclusión es engañosa: el grosor no importa *en promedio* porque a 55 °C favorece a la rebanada delgada y a 75 °C a la gruesa, y los dos efectos casi se compensan.

## 4.3.5 Análisis de la interacción: efectos simples

Cuando la interacción es significativa, se comparan los niveles de un factor dentro de cada nivel del otro. A estas comparaciones se les llama **efectos simples**. Las medias de celda son:

| Temperatura | 3 mm | 5 mm | Diferencia (5 − 3) |
|---|---|---|---|
| 55 °C | 78.47 | 75.10 | −3.37 |
| 65 °C | 71.50 | 70.63 | −0.87 |
| 75 °C | 58.87 | 66.77 | 7.90 |

*Temperaturas dentro de cada grosor.* Cada media de celda se basa en \\(n = 3\\) observaciones, y el error tiene 12 grados de libertad. La diferencia honestamente significativa de Tukey para comparar tres medias es

\\[
HSD = q\_{0.05}(3, 12)\sqrt{\frac{CM\_E}{n}} = 3.773\sqrt{\frac{4.344}{3}} = 4.54.
\\]

Con 3 mm, las tres temperaturas difieren entre sí (diferencias de 6.97, 12.63 y 19.60). Con 5 mm, solo 55 °C y 75 °C difieren (8.33); las diferencias 55–65 (4.47) y 65–75 (3.87) no alcanzan el umbral.

*Grosores dentro de cada temperatura.* Para comparar dos medias de celda, la diferencia mínima significativa es

\\[
LSD = t\_{0.025,\\,12}\sqrt{\frac{2\\,CM\_E}{n}} = 2.179\sqrt{\frac{2(4.344)}{3}} = 3.71.
\\]

Solo a 75 °C la diferencia entre grosores es significativa: la rebanada de 5 mm retiene 7.9 puntos más. A 55 °C la ventaja de 3.4 puntos de la rebanada delgada queda en el límite y no es significativa al 5 %.

Al hacer varias pruebas de efectos simples, la tasa de error por familia aumenta. Si el número de comparaciones es grande, conviene ajustar el nivel con Bonferroni o usar el HSD de Tukey sobre las \\(ab\\) medias de celda.

**Conclusión en el lenguaje del problema.** La temperatura es el factor dominante: la retención cae al subir de 55 a 75 °C. A temperaturas bajas el grosor apenas importa; a 75 °C, cortar rebanadas de 5 mm recupera casi 8 puntos de vitamina C. Si la planta necesita secar a 75 °C por razones de capacidad, debe usar rebanadas gruesas. Si la retención es la prioridad, conviene secar a 55 °C, con cualquiera de los dos grosores.

La verificación de supuestos se hace con los residuales \\(e\_{ijk} = Y\_{ijk} - \bar{Y}\_{ij\cdot}\\), igual que en la Sección 2.3. Para estos datos, la prueba de Shapiro–Wilk da \\(p = 0.72\\) y la de Levene entre las seis celdas \\(p = 0.27\\); no hay evidencia contra los supuestos.

## 4.3.6 Una sola observación por celda

Si \\(n = 1\\), entonces \\(SC\_E = 0\\) con cero grados de libertad y no es posible estimar \\(\sigma^2\\) con el modelo completo. Hay dos salidas. La primera es suponer que la interacción es nula y usar \\(CM\_{AB}\\) como estimador del error; el análisis coincide entonces con el de un DBCA, con \\(B\\) en el papel de los bloques. La segunda es la **prueba de no aditividad de Tukey**, que dedica un grado de libertad a una forma particular de interacción, \\((\tau\beta)\_{ij} = \gamma\\,\tau\_i\beta\_j\\), y usa el resto como error. Ambas salidas descansan en un supuesto que los datos no pueden verificar por completo; por eso, siempre que el costo lo permita, conviene replicar.

> **Actividad 4.3.** Con los datos del Ejemplo 4.3, verifique que las medias de celda del Ejemplo 4.1 son las de las cuatro esquinas (55 y 75 °C con 3 y 5 mm). Calcule los estimadores \\(\hat{\tau}\_i = \bar{Y}\_{i\cdot\cdot} - \bar{Y}\_{\cdot\cdot\cdot}\\), \\(\hat{\beta}\_j\\) y \\((\widehat{\tau\beta})\_{ij}\\), y compruebe que las interacciones estimadas suman cero por renglón y por columna.
