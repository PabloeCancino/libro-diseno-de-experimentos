# 4.4 Diseño factorial con tres factores

## 4.4.1 Modelo y tabla de análisis

Con tres factores \\(A\\), \\(B\\) y \\(C\\) de \\(a\\), \\(b\\) y \\(c\\) niveles y \\(n\\) réplicas por tratamiento, el modelo de efectos fijos es

\\[
Y\_{ijkl} = \mu + \tau\_i + \beta\_j + \gamma\_k + (\tau\beta)\_{ij} + (\tau\gamma)\_{ik} + (\beta\gamma)\_{jk} + (\tau\beta\gamma)\_{ijk} + \varepsilon\_{ijkl},
\\]

con \\(l = 1, \dots, n\\), restricciones de suma cero sobre cada índice de cada término y errores independientes \\(\mathcal{N}(0, \sigma^2)\\). Aparecen tres efectos principales, tres interacciones dobles y una interacción triple. La interacción triple \\(ABC\\) indica que la interacción entre dos factores cambia según el nivel del tercero.

La descomposición de la variabilidad extiende el Teorema 4.1, con la misma técnica de demostración:

| Fuente | gl | \\(\mathbb{E}[CM]\\) | \\(F\_0\\) |
|---|---|---|---|
| \\(A\\) | \\(a - 1\\) | \\(\sigma^2 + \dfrac{bcn\sum\tau\_i^2}{a-1}\\) | \\(CM\_A/CM\_E\\) |
| \\(B\\) | \\(b - 1\\) | \\(\sigma^2 + \dfrac{acn\sum\beta\_j^2}{b-1}\\) | \\(CM\_B/CM\_E\\) |
| \\(C\\) | \\(c - 1\\) | \\(\sigma^2 + \dfrac{abn\sum\gamma\_k^2}{c-1}\\) | \\(CM\_C/CM\_E\\) |
| \\(AB\\) | \\((a-1)(b-1)\\) | \\(\sigma^2 + \dfrac{cn\sum\sum(\tau\beta)\_{ij}^2}{(a-1)(b-1)}\\) | \\(CM\_{AB}/CM\_E\\) |
| \\(AC\\) | \\((a-1)(c-1)\\) | \\(\sigma^2 + \dfrac{bn\sum\sum(\tau\gamma)\_{ik}^2}{(a-1)(c-1)}\\) | \\(CM\_{AC}/CM\_E\\) |
| \\(BC\\) | \\((b-1)(c-1)\\) | \\(\sigma^2 + \dfrac{an\sum\sum(\beta\gamma)\_{jk}^2}{(b-1)(c-1)}\\) | \\(CM\_{BC}/CM\_E\\) |
| \\(ABC\\) | \\((a-1)(b-1)(c-1)\\) | \\(\sigma^2 + \dfrac{n\sum\sum\sum(\tau\beta\gamma)\_{ijk}^2}{(a-1)(b-1)(c-1)}\\) | \\(CM\_{ABC}/CM\_E\\) |
| Error | \\(abc(n-1)\\) | \\(\sigma^2\\) | |
| Total | \\(abcn - 1\\) | | |

Las sumas de cuadrados se calculan con totales. Por ejemplo, \\(SC\_{AB} = SC\_{\text{Subtot}(AB)} - SC\_A - SC\_B\\), donde \\(SC\_{\text{Subtot}(AB)} = \frac{1}{cn}\sum\_i\sum\_j Y\_{ij\cdot\cdot}^2 - Y\_{\cdot\cdot\cdot\cdot}^2/N\\), y la interacción triple se obtiene restando de la suma de cuadrados de las \\(abc\\) celdas todos los efectos de orden menor. En la práctica el cálculo se hace con software (Sección 4.7); lo importante es entender qué compara cada fila.

## 4.4.2 El caso de dos niveles: contrastes

Cuando los tres factores tienen dos niveles, el análisis se simplifica con la notación de signos. Se codifica cada factor con \\(-1\\) (nivel bajo) y \\(+1\\) (nivel alto), y cada tratamiento se nombra con las letras minúsculas de los factores que están en su nivel alto: \\((1)\\) para todos bajos, \\(a\\), \\(b\\), \\(ab\\), \\(c\\), \\(ac\\), \\(bc\\) y \\(abc\\). El mismo símbolo denota el total de las \\(n\\) observaciones del tratamiento.

Los signos de la columna de una interacción se obtienen multiplicando los de sus factores:

| Tratamiento | \\(A\\) | \\(B\\) | \\(AB\\) | \\(C\\) | \\(AC\\) | \\(BC\\) | \\(ABC\\) |
|---|---|---|---|---|---|---|---|
| \\((1)\\) | − | − | + | − | + | + | − |
| \\(a\\) | + | − | − | − | − | + | + |
| \\(b\\) | − | + | − | − | + | − | + |
| \\(ab\\) | + | + | + | − | − | − | − |
| \\(c\\) | − | − | + | + | − | − | + |
| \\(ac\\) | + | − | − | + | + | − | − |
| \\(bc\\) | − | + | − | + | − | + | − |
| \\(abc\\) | + | + | + | + | + | + | + |

El **contraste** de un efecto es la suma de los totales con los signos de su columna. Para el factorial \\(2^3\\) con \\(n\\) réplicas,

\\[
\text{Efecto} = \frac{\text{Contraste}}{4n}, \qquad SC = \frac{\text{Contraste}^2}{8n}.
\\]

Cada efecto tiene un grado de libertad. La fórmula del efecto generaliza la Definición 4.2: el contraste dividido entre \\(4n\\) es la media de las \\(4n\\) observaciones con el factor alto menos la media de las \\(4n\\) con el factor bajo. La Unidad 5 desarrolla estos diseños para cualquier número de factores.

## 4.4.3 Ejemplo

**Ejemplo 4.4 (Pardeamiento del mango).** El oscurecimiento del mango durante el secado reduce su valor comercial. Se estudian tres factores con dos niveles: temperatura \\(T\\) (60 y 70 °C), grosor \\(G\\) (3 y 5 mm) y pretratamiento \\(P\\) (sin tratamiento o inmersión en ácido cítrico). El nivel alto de \\(P\\) es la inmersión. Con \\(n = 2\\) réplicas, las 16 corridas se hicieron en orden aleatorio y se midió un índice de pardeamiento, en el que valores mayores indican más oscurecimiento (`datos/u4_pardeamiento.csv`, con el orden de ejecución en la columna `orden`). Los totales de tratamiento son

| \\((1)\\) | \\(t\\) | \\(g\\) | \\(tg\\) | \\(p\\) | \\(tp\\) | \\(gp\\) | \\(tgp\\) |
|---|---|---|---|---|---|---|---|
| 33.4 | 56.8 | 37.6 | 58.9 | 26.8 | 36.7 | 32.1 | 40.1 |

El contraste de \\(T\\) es

\\[
-33.4 + 56.8 - 37.6 + 58.9 - 26.8 + 36.7 - 32.1 + 40.1 = 62.6,
\\]

de donde \\(\text{Efecto}(T) = 62.6/8 = 7.825\\) y \\(SC(T) = 62.6^2/16 = 244.92\\). Procediendo igual con las demás columnas:

| Efecto | Contraste | Estimación | SC | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| \\(T\\) | 62.6 | 7.825 | 244.923 | 431.58 | \\(< 0.0001\\) |
| \\(G\\) | 15.0 | 1.875 | 14.063 | 24.78 | 0.0011 |
| \\(P\\) | −51.0 | −6.375 | 162.563 | 286.45 | \\(< 0.0001\\) |
| \\(TG\\) | −4.0 | −0.500 | 1.000 | 1.76 | 0.221 |
| \\(TP\\) | −26.8 | −3.350 | 44.890 | 79.10 | \\(< 0.0001\\) |
| \\(GP\\) | 2.4 | 0.300 | 0.360 | 0.63 | 0.449 |
| \\(TGP\\) | 0.2 | 0.025 | 0.003 | 0.00 | 0.949 |
| Error | | | 4.540 | | |
| Total | | | 472.340 | | |

El error tiene \\(2^3(2 - 1) = 8\\) grados de libertad y \\(CM\_E = 4.54/8 = 0.5675\\). Se comprueba que la suma de cuadrados total vale \\(6968.7 - 322.4^2/16 = 472.34\\), igual a la suma de la columna. Con \\(F\_{0.05,\\,1,\\,8} = 5.32\\), son significativos los tres efectos principales y la interacción \\(TP\\).

**Interpretación.** El grosor actúa de manera aditiva: las rebanadas de 5 mm se oscurecen 1.9 unidades más, en cualquier condición. La temperatura y el pretratamiento interactúan, y se interpretan juntos con las medias de sus cuatro combinaciones:

| | Sin tratamiento | Ácido cítrico | Reducción por el cítrico |
|---|---|---|---|
| 60 °C | 17.750 | 14.725 | 3.025 |
| 70 °C | 28.925 | 19.200 | 9.725 |

A 60 °C el ácido cítrico reduce poco el pardeamiento; a 70 °C lo reduce casi en 10 unidades. Dicho de otro modo, el pretratamiento protege más precisamente donde el daño es mayor. La recomendación es secar a 60 °C con rebanadas de 3 mm y ácido cítrico; si la planta necesita 70 °C, el pretratamiento deja de ser opcional.

## 4.4.4 Principio de jerarquía

Cuando una interacción es significativa, los factores que la forman se conservan en el modelo aunque su efecto principal no lo sea. Este **principio de jerarquía** evita modelos difíciles de interpretar, como uno que incluyera \\(TP\\) pero no \\(T\\). En los experimentos con muchos factores se observa además que los efectos principales y las interacciones dobles suelen dominar, mientras que las interacciones de orden tres o mayor suelen ser pequeñas. Esta regularidad empírica, llamada **principio de esparcimiento de efectos**, es la base de los diseños fraccionados de la Unidad 5.

> **Actividad 4.4.** Calcule a mano los contrastes de \\(P\\) y de \\(TP\\) del Ejemplo 4.4 con la tabla de signos y verifique los valores de la tabla. Explique con sus palabras por qué el signo negativo de \\(TP\\) significa que el ácido cítrico es más útil a 70 °C.
