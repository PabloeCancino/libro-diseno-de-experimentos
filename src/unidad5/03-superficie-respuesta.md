# 5.3 Introducción a la metodología de superficie de respuesta

Los diseños de las secciones anteriores responden a la pregunta de cuáles factores importan. Una vez identificados, la pregunta cambia: en qué niveles conviene operarlos. Cuando los factores son cuantitativos, la respuesta se modela como una función continua \\(y = f(x\_1, \dots, x\_k) + \varepsilon\\) de los niveles codificados, y se busca la región donde esa función alcanza su mejor valor. A este conjunto de técnicas se le llama **metodología de superficie de respuesta** (MSR). La propusieron Box y Wilson (1951) para la industria química, y su lógica es la de la experimentación secuencial de la Sección 5.2.5: cada experimento decide cuál es el siguiente.

## 5.3.1 La estrategia secuencial

La función \\(f\\) es desconocida, pero en una región pequeña se puede aproximar por un polinomio de Taylor. Lejos del óptimo basta un **modelo de primer orden**,

\\[
y = \beta\_0 + \sum\_{j=1}^k \beta\_j x\_j + \varepsilon,
\\]

que se ajusta con un factorial \\(2^k\\) o una fracción de resolución III o mayor, con puntos centrales para probar la curvatura (Proposición 5.1). Mientras la curvatura no sea significativa, la superficie es aproximadamente un plano y conviene moverse en la dirección en que crece más rápido. Cuando la curvatura se vuelve significativa, la región experimental ya contiene o está cerca del óptimo, y hace falta un **modelo de segundo orden**,

\\[
y = \beta\_0 + \sum\_{j=1}^k \beta\_j x\_j + \sum\_{j=1}^k \beta\_{jj} x\_j^2 + \sum\_{i<j} \beta\_{ij} x\_i x\_j + \varepsilon.
\\]

## 5.3.2 Trayectoria de máximo ascenso

**Proposición 5.4.** Sea \\(\hat{y} = b\_0 + \mathbf{b}^{\top}\mathbf{x}\\) el modelo de primer orden ajustado, con \\(\mathbf{b} \neq \mathbf{0}\\). Entre todos los puntos a distancia \\(r\\) del centro del diseño, \\(\hat{y}\\) es máxima en \\(\mathbf{x} = r\\,\mathbf{b}/\lVert\mathbf{b}\rVert\\).

*Demostración.* Por la desigualdad de Cauchy-Schwarz, si \\(\lVert\mathbf{x}\rVert = r\\), entonces \\(\mathbf{b}^{\top}\mathbf{x} \le \lVert\mathbf{b}\rVert\\,r\\), con igualdad si y solo si \\(\mathbf{x}\\) es un múltiplo positivo de \\(\mathbf{b}\\). \\(\blacksquare\\)

La **trayectoria de máximo ascenso** es la semirrecta \\(\\{t\mathbf{b} : t \ge 0\\}\\): cada factor se mueve en proporción a su coeficiente. En la práctica se elige un factor de referencia, se fija su incremento en unidades naturales, se calculan los incrementos de los demás y se corren experimentos sencillos a lo largo de la trayectoria hasta que la respuesta deja de mejorar. Alrededor del mejor punto se corre un nuevo factorial y el ciclo se repite. Para minimizar se usa la dirección \\(-\mathbf{b}\\).

La dirección depende de la escala de codificación. Por eso es importante que las unidades codificadas tengan un significado comparable, por ejemplo que \\(\pm 1\\) represente para cada factor un cambio que el experimentador considera de magnitud similar.

## 5.3.3 El diseño central compuesto

Para estimar los \\(1 + 2k + \binom{k}{2}\\) parámetros del modelo de segundo orden, cada factor necesita al menos tres niveles. El diseño más usado agrega corridas a un factorial que ya se tiene, de modo que se aprovecha lo hecho.

**Definición 5.2 (Diseño central compuesto).** Un *diseño central compuesto* (DCC) con \\(k\\) factores consta de \\(n\_F\\) corridas de un factorial \\(2^k\\) (o de una fracción de resolución V), \\(2k\\) corridas **axiales** en los puntos \\((\pm\alpha, 0, \dots, 0), \dots, (0, \dots, 0, \pm\alpha)\\), y \\(n\_C\\) corridas en el centro.

**Definición 5.3 (Diseño rotable).** Un diseño es *rotable* si la varianza de la respuesta predicha, \\(\operatorname{Var}[\hat{y}(\mathbf{x})]\\), depende de \\(\mathbf{x}\\) solo a través de \\(\lVert\mathbf{x}\rVert\\).

En un diseño rotable el modelo predice con la misma precisión en todas las direcciones, lo cual es deseable cuando no se sabe de antemano hacia dónde está el óptimo. Box y Hunter (1957) demostraron que un diseño para el modelo de segundo orden con momentos impares nulos es rotable si y solo si sus momentos de cuarto orden cumplen

\\[
\sum\_u x\_{uj}^4 = 3\sum\_u x\_{uj}^2 x\_{ul}^2 \qquad \text{para todo } j \neq l,
\\]

y los momentos de segundo orden \\(\sum\_u x\_{uj}^2\\) son iguales para todos los factores. Aceptamos este criterio sin demostración.

**Proposición 5.5.** Un diseño central compuesto con factorial completo es rotable si y solo si \\(\alpha = n\_F^{1/4}\\).

*Demostración.* Las corridas factoriales tienen \\(x\_{uj}^4 = x\_{uj}^2x\_{ul}^2 = 1\\); de las axiales, solo dos tienen \\(x\_{uj} \neq 0\\), con \\(x\_{uj}^4 = \alpha^4\\), y ninguna tiene a la vez \\(x\_{uj}\\) y \\(x\_{ul}\\) distintos de cero; las centrales no contribuyen. Así, \\(\sum\_u x\_{uj}^4 = n\_F + 2\alpha^4\\) y \\(\sum\_u x\_{uj}^2x\_{ul}^2 = n\_F\\). La condición del criterio es \\(n\_F + 2\alpha^4 = 3n\_F\\), es decir, \\(\alpha^4 = n\_F\\). Los segundos momentos son iguales por simetría y los impares se anulan. \\(\blacksquare\\)

Con \\(k = 2\\), \\(n\_F = 4\\) y \\(\alpha = \sqrt{2} \approx 1.414\\): las ocho corridas no centrales quedan sobre una circunferencia. Las corridas centrales, de tres a cinco en la práctica, estiman el error puro y estabilizan la varianza de \\(\hat{y}\\) cerca del centro.

## 5.3.4 Análisis canónico

El modelo de segundo orden ajustado se escribe en forma matricial

\\[
\hat{y} = b\_0 + \mathbf{x}^{\top}\mathbf{b} + \mathbf{x}^{\top}\mathbf{B}\mathbf{x},
\\]

donde \\(\mathbf{b} = (b\_1, \dots, b\_k)^{\top}\\) y \\(\mathbf{B}\\) es la matriz simétrica con diagonal \\(b\_{11}, \dots, b\_{kk}\\) y entradas \\(b\_{ij}/2\\) fuera de ella.

**Teorema 5.2.** Si \\(\mathbf{B}\\) es invertible, el único punto estacionario de \\(\hat{y}\\) es

\\[
\mathbf{x}\_s = -\tfrac{1}{2}\mathbf{B}^{-1}\mathbf{b}, \qquad \text{con} \qquad \hat{y}\_s = b\_0 + \tfrac{1}{2}\mathbf{x}\_s^{\top}\mathbf{b}.
\\]

Si \\(\mathbf{B} = \mathbf{M}\boldsymbol{\Lambda}\mathbf{M}^{\top}\\) es su descomposición espectral, con \\(\mathbf{M}\\) ortogonal y \\(\boldsymbol{\Lambda} = \operatorname{diag}(\lambda\_1, \dots, \lambda\_k)\\), y \\(\mathbf{w} = \mathbf{M}^{\top}(\mathbf{x} - \mathbf{x}\_s)\\), entonces

\\[
\hat{y} = \hat{y}\_s + \sum\_{j=1}^k \lambda\_j w\_j^2.
\\]

En consecuencia, \\(\mathbf{x}\_s\\) es un máximo si todos los \\(\lambda\_j\\) son negativos, un mínimo si todos son positivos y un punto silla si hay de ambos signos.

*Demostración.* El gradiente es \\(\nabla\hat{y} = \mathbf{b} + 2\mathbf{B}\mathbf{x}\\), que se anula solo en \\(\mathbf{x}\_s\\). Con \\(\mathbf{x} = \mathbf{x}\_s + \mathbf{z}\\) y usando \\(\mathbf{b} = -2\mathbf{B}\mathbf{x}\_s\\),

\\[
\hat{y} = b\_0 + \mathbf{x}\_s^{\top}\mathbf{b} + \mathbf{x}\_s^{\top}\mathbf{B}\mathbf{x}\_s + \mathbf{z}^{\top}(\mathbf{b} + 2\mathbf{B}\mathbf{x}\_s) + \mathbf{z}^{\top}\mathbf{B}\mathbf{z}
= \hat{y}\_s + \mathbf{z}^{\top}\mathbf{B}\mathbf{z},
\\]

porque \\(\mathbf{x}\_s^{\top}\mathbf{B}\mathbf{x}\_s = -\tfrac{1}{2}\mathbf{x}\_s^{\top}\mathbf{b}\\), de donde \\(b\_0 + \mathbf{x}\_s^{\top}\mathbf{b} + \mathbf{x}\_s^{\top}\mathbf{B}\mathbf{x}\_s = \hat{y}\_s\\). Finalmente, \\(\mathbf{z}^{\top}\mathbf{B}\mathbf{z} = \mathbf{z}^{\top}\mathbf{M}\boldsymbol{\Lambda}\mathbf{M}^{\top}\mathbf{z} = \mathbf{w}^{\top}\boldsymbol{\Lambda}\mathbf{w}\\). La clasificación se sigue de que \\(\sum\_j \lambda\_j w\_j^2\\) es negativa para todo \\(\mathbf{w} \neq \mathbf{0}\\) si y solo si todos los \\(\lambda\_j\\) son negativos, y análogamente en los otros casos. \\(\blacksquare\\)

Los valores propios dicen más que la naturaleza del punto. Si uno de ellos es pequeño en valor absoluto, la superficie es casi plana en la dirección de su vector propio: hay una **cresta** a lo largo de la cual se puede mover la operación sin perder mucho en la respuesta, lo que da flexibilidad para atender otros criterios, como el costo. Si \\(\mathbf{x}\_s\\) queda fuera de la región experimental, el modelo no es confiable ahí y lo indicado es explorar en esa dirección con un nuevo experimento.

## 5.3.5 Ejemplo

**Ejemplo 5.4 (Aceptación sensorial del mango deshidratado).** El Ejemplo 5.1 mostró que la temperatura alta y las rebanadas delgadas acortan el secado. Pero un secado demasiado agresivo endurece y oscurece el producto, y uno demasiado suave lo deja chicloso. Con la velocidad del aire fija en 2.0 m/s, se estudian la temperatura \\(x\_1\\) (65 ± 5 °C) y el grosor \\(x\_2\\) (4 ± 1 mm), y la respuesta es la aceptación promedio de un panel de diez jueces en una escala hedónica de 1 a 9 (`datos/u5_ccd_aceptacion.csv`).

*Primera etapa.* Se corre un factorial \\(2^2\\) con cinco puntos centrales:

| \\(x\_1\\) | \\(x\_2\\) | Temperatura (°C) | Grosor (mm) | Aceptación |
|---|---|---|---|---|
| −1 | −1 | 60 | 3 | 5.71 |
| 1 | −1 | 70 | 3 | 7.17 |
| −1 | 1 | 60 | 5 | 5.92 |
| 1 | 1 | 70 | 5 | 5.99 |
| 0 | 0 | 65 | 4 | 7.25, 7.14, 7.32, 7.16, 7.28 |

La media de las corridas factoriales es \\(\bar{y}\_F = 6.198\\) y la de las centrales \\(\bar{y}\_C = 7.230\\), con \\(CM\_E = 0.006\\) de error puro (4 gl). Por la Proposición 5.1, \\(SC\_{\text{Curv}} = 4 \cdot 5 (6.198 - 7.230)^2/9 = 2.369\\) y \\(F\_0 = 394.8\\). La curvatura es enorme: el centro es mucho mejor que las esquinas, la región ya contiene al óptimo y la trayectoria de máximo ascenso no tiene sentido aquí.

*Segunda etapa.* Se agregan las cuatro corridas axiales con \\(\alpha = \sqrt{2}\\), que completan un DCC rotable de 13 corridas:

| \\(x\_1\\) | \\(x\_2\\) | Temperatura (°C) | Grosor (mm) | Aceptación |
|---|---|---|---|---|
| −1.414 | 0 | 57.9 | 4.00 | 5.64 |
| 1.414 | 0 | 72.1 | 4.00 | 6.71 |
| 0 | −1.414 | 65.0 | 2.59 | 6.75 |
| 0 | 1.414 | 65.0 | 5.41 | 5.90 |

El modelo de segundo orden ajustado por mínimos cuadrados es

\\[
\hat{y} = 7.230 + 0.380\\,x\_1 - 0.272\\,x\_2 - 0.541\\,x\_1^2 - 0.466\\,x\_2^2 - 0.348\\,x\_1x\_2,
\\]

con todos los coeficientes significativos (el menor estadístico \\(t\\) en valor absoluto es 9.7, con 7 gl), \\(R^2 = 0.993\\) y \\(CM\_E = 0.0052\\). La prueba de **falta de ajuste**, que compara la parte del error que no es error puro (\\(SC = 0.012\\), 3 gl) con el error puro (\\(SC = 0.024\\), 4 gl), da \\(F\_0 = 0.68\\) y valor \\(p = 0.61\\): el modelo cuadrático describe bien los datos.

*Análisis canónico.* Con

\\[
\mathbf{b} = \begin{pmatrix} 0.380 \\\\ -0.272 \end{pmatrix}, \qquad
\mathbf{B} = \begin{pmatrix} -0.541 & -0.174 \\\\ -0.174 & -0.466 \end{pmatrix},
\\]

el Teorema 5.2 da \\(\mathbf{x}\_s = (0.506, -0.480)\\), es decir, 67.5 °C y 3.5 mm, con aceptación predicha \\(\hat{y}\_s = 7.39\\). Los valores propios de \\(\mathbf{B}\\) son \\(-0.681\\) y \\(-0.325\\), ambos negativos, así que el punto es un máximo y la forma canónica es

\\[
\hat{y} = 7.39 - 0.681\\,w\_1^2 - 0.325\\,w\_2^2.
\\]

La superficie cae el doble de rápido en la dirección de \\(w\_1\\) que en la de \\(w\_2\\). El vector propio de \\(\lambda\_2 = -0.325\\) es \\((0.628, -0.778)\\) en unidades codificadas: aumentar la temperatura a la vez que se adelgaza la rebanada, o al revés, cuesta poca aceptación. Esto le da margen a la planta: si conviene secar más rápido (más temperatura, rebanada más delgada, como pedía el Ejemplo 5.1), puede moverse a lo largo de esa dirección con una pérdida pequeña de calidad. Un desplazamiento de media unidad codificada en esa dirección reduce la aceptación predicha en apenas \\(0.325 \cdot 0.25 = 0.08\\) puntos.

La Figura 5.4 reúne el ejemplo completo: las trece corridas del diseño, las curvas de nivel del modelo ajustado y el punto estacionario. Las elipses son alargadas porque los dos valores propios son distintos, y su eje largo es la dirección del vector propio de \\(\lambda\_2\\), donde la aceptación baja despacio.

<figure class="figura">
<img src="../img/unidad5/superficie-ccd.svg" alt="Curvas de nivel elípticas de la aceptación predicha, con temperatura de 56 a 74 °C en el eje horizontal y grosor de 2.3 a 5.7 mm en el vertical. Los cuatro puntos factoriales en las esquinas del cuadrado de 60 a 70 °C y 3 a 5 mm, cuatro puntos axiales sobre una circunferencia y el punto central en 65 °C y 4 mm. El máximo está en 67.5 °C y 3.5 mm con valor 7.39. Una línea discontinua cruza el máximo en diagonal, de arriba a la izquierda hacia abajo a la derecha, a lo largo del eje largo de las elipses." width="600">
<figcaption><strong>Figura 5.4.</strong> Superficie de respuesta del Ejemplo 5.4: curvas de nivel del modelo de segundo orden, diseño central compuesto rotable y punto estacionario. La línea discontinua sigue la cresta: más temperatura con rebanada más delgada, o al revés, cuesta poca aceptación. Generada con <code>graficas/u5_superficie_ccd.py</code>, que ajusta el modelo desde <code>datos/u5_ccd_aceptacion.csv</code>.</figcaption>
</figure>

## 5.3.6 Alcances

El ejemplo muestra el ciclo completo con dos factores. Con más factores, el DCC se construye sobre una fracción de resolución V para ahorrar corridas, y existen alternativas como los diseños de Box-Behnken, que evitan las combinaciones extremas de todos los factores a la vez. Cuando hay varias respuestas, como aceptación, tiempo de secado y costo, se combinan mediante funciones de deseabilidad. Estos temas, y la teoría de la optimalidad de diseños, se estudian en los textos especializados citados en el Apéndice D. Los cálculos de esta sección se reproducen en el laboratorio (Sección 5.4.6).

> **Actividad 5.3.** (a) Verifique que las ocho corridas no centrales del Ejemplo 5.4 están a la misma distancia del centro en unidades codificadas. (b) Calcule \\(\mathbf{x}\_s\\) a mano con la fórmula del Teorema 5.2 y compruebe el valor de \\(\hat{y}\_s\\). (c) Si la planta decide operar a 70 °C, use el modelo ajustado para encontrar el grosor que maximiza la aceptación a esa temperatura.
