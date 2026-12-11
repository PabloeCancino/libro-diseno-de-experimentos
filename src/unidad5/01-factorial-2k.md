# 5.1 Diseños factoriales \\(2^k\\)

Esta unidad es complementaria. Desarrolla los factoriales con todos los factores en dos niveles, que la Sección 4.4.2 presentó para \\(k = 3\\), y los diseños fraccionados que se derivan de ellos. Son los diseños más usados en la industria para las primeras etapas de un estudio, cuando hay muchos factores candidatos y se quiere identificar los pocos que importan. A esa tarea se le llama **cribado** de factores. La Sección 5.3 da el paso siguiente: una vez identificados los factores activos, localizar las condiciones de operación óptimas con la metodología de superficie de respuesta.

## 5.1.1 Notación y cálculo de efectos

En un factorial \\(2^k\\) cada factor tiene un nivel bajo, codificado \\(-1\\), y un nivel alto, codificado \\(+1\\). Los \\(2^k\\) tratamientos se nombran con las letras minúsculas de los factores en nivel alto, y se escriben en **orden estándar** (orden de Yates): cada nueva letra se multiplica por todos los tratamientos anteriores. Para \\(k = 4\\):

\\[
(1),\ a,\ b,\ ab,\ c,\ ac,\ bc,\ abc,\ d,\ ad,\ bd,\ abd,\ cd,\ acd,\ bcd,\ abcd.
\\]

En la matriz de diseño, la columna de cada interacción es el producto, elemento por elemento, de las columnas de sus factores. Con \\(k\\) factores hay \\(2^k - 1\\) efectos: \\(k\\) principales, \\(\binom{k}{2}\\) interacciones dobles, y así hasta una interacción de orden \\(k\\).

**Teorema 5.1.** En un factorial \\(2^k\\) con \\(n\\) réplicas, sean \\(x\_{u}\\) los signos (\\(\pm 1\\)) de la columna de un efecto y \\(y\_u\\) los totales de los tratamientos. El contraste del efecto es \\(\sum\_u x\_u y\_u\\) y

\\[
\text{Efecto} = \frac{\text{Contraste}}{n\\,2^{k-1}}, \qquad
SC = \frac{\text{Contraste}^2}{n\\,2^k}, \qquad
\operatorname{Var}(\text{Efecto}) = \frac{\sigma^2}{n\\,2^{k-2}}.
\\]

Las \\(2^k - 1\\) columnas son mutuamente ortogonales y sus sumas de cuadrados suman \\(SC\_{Trat}\\).

*Demostración.* Cada columna tiene \\(2^{k-1}\\) signos positivos y \\(2^{k-1}\\) negativos. El efecto es la media de las \\(n2^{k-1}\\) observaciones con signo \\(+\\) menos la media de las \\(n2^{k-1}\\) con signo \\(-\\), es decir, \\(\text{Contraste}/(n2^{k-1})\\). Su varianza es \\(\sigma^2/(n2^{k-1}) + \sigma^2/(n2^{k-1}) = \sigma^2/(n2^{k-2})\\).

Para la ortogonalidad, el producto de dos columnas distintas es la columna de otro efecto (el producto de factores que aparecen un número impar de veces en ambos), y toda columna de efecto suma cero. Las \\(2^k\\) columnas formadas por la de unos y las de los efectos son entonces una base ortogonal de \\(\mathbb{R}^{2^k}\\), con norma al cuadrado \\(2^k\\) cada una. Al proyectar el vector de medias de tratamiento sobre esa base, la suma de cuadrados asociada a cada columna es \\(n(\sum\_u x\_u \bar{y}\_u)^2/2^k = \text{Contraste}^2/(n2^k)\\), y por el teorema de Pitágoras las \\(2^k - 1\\) componentes suman \\(n\sum\_u (\bar{y}\_u - \bar{y})^2 = SC\_{Trat}\\). \\(\blacksquare\\)

## 5.1.2 Modelo de regresión

Con las variables codificadas \\(x\_1, \dots, x\_k \in \\{-1, +1\\}\\), el factorial \\(2^k\\) equivale a un modelo de regresión lineal con términos de interacción. Para \\(k = 2\\),

\\[
Y = \beta\_0 + \beta\_1 x\_1 + \beta\_2 x\_2 + \beta\_{12}x\_1x\_2 + \varepsilon.
\\]

Por la ortogonalidad de las columnas, el estimador de mínimos cuadrados de cada coeficiente es el contraste dividido entre \\(n2^k\\), de modo que **cada coeficiente es la mitad del efecto correspondiente**: el efecto mide el cambio de \\(-1\\) a \\(+1\\), dos unidades de la variable codificada. El modelo ajustado sirve para predecir la respuesta en cualquier combinación de niveles, incluidos puntos intermedios si los factores son cuantitativos.

## 5.1.3 Una sola réplica

Con \\(k = 4\\) o más factores, el costo de las réplicas suele ser prohibitivo, y se corre un factorial \\(2^k\\) **sin réplicas**. Entonces hay \\(2^k - 1\\) efectos y ninguna estimación independiente del error. La salida descansa en el principio de esparcimiento de efectos (Sección 4.4.4): si la mayoría de los efectos son nulos, sus estimaciones son puro ruido, con distribución \\(\mathcal{N}(0, \sigma^2/2^{k-2})\\), y se pueden usar para juzgar a los demás.

**Gráfica de probabilidad normal (Daniel, 1959).** Se ordenan las estimaciones de los efectos y se grafican contra los cuantiles de la normal estándar. Los efectos nulos se alinean en una recta que pasa por el origen; los activos se separan de ella. La **gráfica seminormal**, que usa los valores absolutos de los efectos contra los cuantiles de la distribución seminormal, facilita la lectura porque todos los efectos activos aparecen en el extremo derecho.

**Método de Lenth (1989).** Ofrece un criterio numérico en lugar del juicio visual. Sean \\(c\_1, \dots, c\_m\\) las estimaciones de los \\(m = 2^k - 1\\) efectos.

1. Se calcula \\(s\_0 = 1.5 \cdot \operatorname{mediana}|c\_j|\\).
2. El **pseudoerror estándar** es \\(PSE = 1.5 \cdot \operatorname{mediana}\\{|c\_j| : |c\_j| < 2.5\\,s\_0\\}\\).
3. El **margen de error** es \\(ME = t\_{0.025,\\,d}\cdot PSE\\) con \\(d = m/3\\), y el **margen simultáneo** es \\(SME = t\_{\gamma,\\,d}\cdot PSE\\) con \\(\gamma = (1 - 0.95^{1/m})/2\\).

Un efecto con \\(|c\_j| > ME\\) se considera activo; uno con \\(|c\_j| > SME\\) lo es con un nivel de confianza simultáneo para todos los efectos. El factor 1.5 hace que \\(PSE\\) estime la desviación estándar de un efecto cuando todos son nulos, porque la mediana de \\(|Z|\\) para \\(Z \sim \mathcal{N}(0, 1)\\) es \\(0.674 \approx 1/1.5\\). El segundo paso descarta los efectos grandes, que no son ruido.

**Agrupación.** Una vez identificados los efectos activos, se ajusta el modelo que solo los contiene. Los efectos omitidos pasan al error, que gana sus grados de libertad. Este error está sesgado hacia abajo si se omitió algún efecto activo pequeño, de modo que la tabla de ANOVA que resulta es una herramienta descriptiva más que una prueba formal.

## 5.1.4 Ejemplo

**Ejemplo 5.1 (Tiempo de secado).** Se busca reducir el tiempo que tardan las rebanadas de mango en llegar a 15 % de humedad. Se estudian cuatro factores: temperatura \\(A\\) (60 y 70 °C), velocidad del aire \\(B\\) (1.0 y 2.0 m/s), grosor \\(C\\) (3 y 5 mm) y pretratamiento \\(D\\) (sin tratamiento o ácido cítrico). Se corre un factorial \\(2^4\\) sin réplicas, en orden aleatorio (`datos/u5_secado_2k.csv`). Los tiempos (h) en orden estándar son:

| \\((1)\\) | \\(a\\) | \\(b\\) | \\(ab\\) | \\(c\\) | \\(ac\\) | \\(bc\\) | \\(abc\\) |
|---|---|---|---|---|---|---|---|
| 8.5 | 6.9 | 7.4 | 5.4 | 11.3 | 7.9 | 10.0 | 6.9 |

| \\(d\\) | \\(ad\\) | \\(bd\\) | \\(abd\\) | \\(cd\\) | \\(acd\\) | \\(bcd\\) | \\(abcd\\) |
|---|---|---|---|---|---|---|---|
| 8.5 | 6.8 | 7.4 | 5.7 | 11.0 | 7.8 | 10.0 | 6.9 |

Con el Teorema 5.1 (\\(n = 1\\), \\(k = 4\\), divisor 8 para los efectos y 16 para las sumas de cuadrados):

| Efecto | Estimación | SC | | Efecto | Estimación | SC |
|---|---|---|---|---|---|---|
| \\(A\\) | −2.475 | 24.503 | | \\(BD\\) | 0.100 | 0.040 |
| \\(B\\) | −1.125 | 5.063 | | \\(CD\\) | −0.075 | 0.023 |
| \\(C\\) | 1.900 | 14.440 | | \\(ABC\\) | 0.100 | 0.040 |
| \\(D\\) | −0.025 | 0.003 | | \\(ABD\\) | 0.025 | 0.003 |
| \\(AB\\) | 0.000 | 0.000 | | \\(ACD\\) | 0.000 | 0.000 |
| \\(AC\\) | −0.725 | 2.103 | | \\(BCD\\) | 0.000 | 0.000 |
| \\(AD\\) | 0.050 | 0.010 | | \\(ABCD\\) | −0.075 | 0.023 |
| \\(BC\\) | 0.075 | 0.023 | | | | |

*Método de Lenth.* La mediana de los quince valores absolutos es 0.075, de modo que \\(s\_0 = 0.1125\\). Excluyendo los efectos mayores que \\(2.5 s\_0 = 0.281\\) (que son \\(A\\), \\(B\\), \\(C\\) y \\(AC\\)), la mediana de los once restantes es 0.05 y \\(PSE = 0.075\\). Con \\(d = 5\\), \\(t\_{0.025,\\,5} = 2.571\\) y \\(ME = 0.193\\); con \\(\gamma = (1 - 0.95^{1/15})/2 = 0.0017\\), \\(t\_{\gamma,\\,5} = 5.219\\) y \\(SME = 0.391\\). Los efectos \\(A\\), \\(B\\), \\(C\\) y \\(AC\\) superan ambos márgenes; ningún otro supera siquiera \\(ME\\).

La gráfica seminormal de la Figura 5.1 dice lo mismo a simple vista. Los once efectos pequeños se apilan junto al origen sobre la recta de pendiente \\(1/PSE\\), como corresponde a puro ruido, y los cuatro activos quedan aislados a la derecha, lejos de ambos márgenes.

<figure class="figura">
<img src="../img/unidad5/seminormal-lenth.svg" alt="Gráfica seminormal de los quince efectos. Once puntos huecos se alinean cerca del origen sobre una recta discontinua empinada. Cuatro puntos azules, AC (−0.725), B (−1.125), C (+1.900) y A (−2.475), quedan a la derecha de las líneas verticales ME = 0.193 y SME = 0.391." width="640">
<figcaption><strong>Figura 5.1.</strong> Gráfica seminormal de los efectos del Ejemplo 5.1 con los márgenes de Lenth. La recta discontinua es la que seguirían los efectos si todos fueran nulos. Generada con <code>graficas/u5_seminormal_lenth.py</code>, que también recalcula los efectos y los márgenes desde <code>datos/u5_secado_2k.csv</code>.</figcaption>
</figure>

*Modelo ajustado.* Con los coeficientes iguales a la mitad de los efectos,

\\[
\hat{y} = 8.025 - 1.2375\\,x\_A - 0.5625\\,x\_B + 0.950\\,x\_C - 0.3625\\,x\_A x\_C.
\\]

Al agrupar los once efectos restantes en el error se obtiene \\(SC\_E = 0.1625\\) con 11 grados de libertad y \\(CM\_E = 0.0148\\).

*Interpretación.* Subir la temperatura y la velocidad del aire acorta el secado, y las rebanadas gruesas lo alargan. La interacción \\(AC\\) negativa dice que la temperatura alta ayuda más con rebanadas gruesas: con 5 mm, pasar de 60 a 70 °C ahorra \\(2(1.2375 + 0.3625) = 3.2\\) h, y con 3 mm solo \\(2(1.2375 - 0.3625) = 1.75\\) h. El pretratamiento no influye en el tiempo de secado, lo cual es una buena noticia, porque en el Ejemplo 4.4 resultó decisivo para el color: se puede usar sin costo en productividad. La combinación más rápida es 70 °C, 2.0 m/s y 3 mm, con tiempo predicho de \\(8.025 - 1.2375 - 0.5625 - 0.950 + 0.3625 = 5.64\\) h; los valores observados en esa combinación fueron 5.4 h (\\(ab\\)) y 5.7 h (\\(abd\\)). Observe el signo del último término: con \\(x\_A = 1\\) y \\(x\_C = -1\\), el producto \\(x\_Ax\_C\\) vale \\(-1\\).

## 5.1.5 Proyección

Como \\(D\\) y todas sus interacciones resultaron inactivos, el diseño se puede leer como un factorial \\(2^3\\) en \\(A\\), \\(B\\) y \\(C\\) con dos réplicas: los dos niveles de \\(D\\) hacen el papel de réplicas. Esta propiedad de **proyección** es general: un factorial \\(2^k\\) en el que solo \\(h\\) factores son activos se proyecta en un factorial \\(2^h\\) completo con \\(2^{k-h}\\) réplicas, que permite estimar el error.

En la Figura 5.2 cada vértice del cubo lleva los dos tiempos observados, sin y con pretratamiento, y en todos los vértices difieren a lo más en 0.3 h. El cubo también deja ver la interacción \\(AC\\): sobre la cara de abajo (3 mm) pasar de 60 a 70 °C ahorra cerca de 1.8 h, y sobre la de arriba (5 mm), más de 3 h.

<figure class="figura">
<img src="../img/unidad5/cubo-2k-secado.svg" alt="Cubo con los factores A (temperatura), B (aire) y C (grosor) en sus aristas. En cada vértice dos tiempos de secado, sin y con pretratamiento: (1) 8.5 y 8.5; a 6.9 y 6.8; b 7.4 y 7.4; ab 5.4 y 5.7; c 11.3 y 11.0; ac 7.9 y 7.8; bc 10.0 y 10.0; abc 6.9 y 6.9." width="640">
<figcaption><strong>Figura 5.2.</strong> El Ejemplo 5.1 proyectado en un factorial \(2^3\) con \(A\), \(B\) y \(C\). Los dos niveles de \(D\) funcionan como réplicas. Generada con <code>graficas/u5_cubo_2k.py</code>.</figcaption>
</figure>

## 5.1.6 Puntos centrales

Un factorial con dos niveles supone que la respuesta cambia linealmente entre ellos. Si todos los factores son cuantitativos, se pueden añadir \\(n\_C\\) corridas en el **punto central** (\\(x\_j = 0\\) para todo \\(j\\)), que no alteran las estimaciones de los efectos y aportan dos cosas: una estimación del error puro con \\(n\_C - 1\\) grados de libertad y una prueba de **curvatura**.

**Proposición 5.1.** Sean \\(\bar{y}\_F\\) la media de las \\(n\_F\\) corridas factoriales y \\(\bar{y}\_C\\) la de las \\(n\_C\\) corridas centrales. La suma de cuadrados

\\[
SC\_{\text{Curv}} = \frac{n\_F n\_C(\bar{y}\_F - \bar{y}\_C)^2}{n\_F + n\_C}
\\]

tiene un grado de libertad, y si no hay curvatura, \\(SC\_{\text{Curv}}/CM\_E \sim F\_{1,\\,\nu}\\), donde \\(CM\_E\\) es el cuadrado medio del error puro con \\(\nu = n\_C - 1\\) grados de libertad.

*Demostración.* Si la superficie es plana, \\(\mathbb{E}[\bar{y}\_F] = \mathbb{E}[\bar{y}\_C] = \beta\_0\\), y \\(\operatorname{Var}(\bar{y}\_F - \bar{y}\_C) = \sigma^2(1/n\_F + 1/n\_C)\\). Por lo tanto \\((\bar{y}\_F - \bar{y}\_C)^2/[\sigma^2(1/n\_F + 1/n\_C)] \sim \chi^2\_1\\), y \\(1/(1/n\_F + 1/n\_C) = n\_Fn\_C/(n\_F + n\_C)\\). La independencia respecto del error puro se debe a que este solo usa las desviaciones de las corridas centrales respecto de su media. \\(\blacksquare\\)

Una curvatura significativa indica que algún término cuadrático es importante, y que el siguiente paso es un diseño de superficie de respuesta (Sección 5.3).

> **Actividad 5.1.** Escriba las 16 filas de la matriz de diseño del Ejemplo 5.1 con las columnas \\(A\\), \\(B\\), \\(C\\), \\(D\\) y \\(AC\\). Calcule a mano el contraste de \\(AC\\) y compruebe el valor de la tabla.
