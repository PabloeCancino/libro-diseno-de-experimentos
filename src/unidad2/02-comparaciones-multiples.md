# 2.2 Comparaciones o pruebas de rango múltiples

## 2.2.1 El problema de las comparaciones múltiples

Cuando el ANOVA rechaza \\(H\_0\\), sabemos que no todas las medias son iguales, pero no cuáles difieren. Las **comparaciones múltiples** responden esa pregunta controlando la probabilidad de error del conjunto de comparaciones.

**Definición 2.3 (Tasa de error por familia).** Dada una familia de pruebas de hipótesis, la *tasa de error por familia* (FWER, por sus siglas en inglés) es la probabilidad de cometer al menos un error tipo I en la familia.

Si se hacen \\(m\\) comparaciones cada una al nivel \\(\alpha\\), la desigualdad de Boole da \\(\text{FWER} \le m\alpha\\). Los métodos de esta sección difieren en cómo controlan esa tasa y, en consecuencia, en su potencia.

En todo lo que sigue suponemos un diseño balanceado con \\(n\\) réplicas, \\(\nu = N - k\\) grados de libertad del error y \\(CM\_E\\) obtenido del ANOVA. Para dos tratamientos \\(i\\) y \\(l\\), el error estándar de la diferencia de medias es

\\[
\text{ee}(\bar{Y}\_{i\cdot} - \bar{Y}\_{l\cdot}) = \sqrt{\frac{2\\,CM\_E}{n}}.
\\]

Usaremos los datos del Ejemplo 2.1, donde \\(CM\_E = 0.330\\), \\(n = 6\\), \\(\nu = 20\\) y las medias ordenadas de menor a mayor son:

| Infrarrojo | Túnel | Convección | Solar |
|---|---|---|---|
| 10.233 | 12.000 | 12.200 | 14.667 |

## 2.2.2 Diferencia mínima significativa (LSD de Fisher)

**Definición 2.4 (LSD).** La *diferencia mínima significativa* al nivel \\(\alpha\\) es

\\[
\text{LSD} = t\_{\alpha/2,\\,\nu}\sqrt{\frac{2\\,CM\_E}{n}}.
\\]

Se declara que \\(\mu\_i \neq \mu\_l\\) si \\(|\bar{Y}\_{i\cdot} - \bar{Y}\_{l\cdot}| > \text{LSD}\\).

El LSD es una prueba \\(t\\) para cada par que usa \\(CM\_E\\) como estimador común de \\(\sigma^2\\). Controla el error por comparación, no por familia, por lo que solo se recomienda después de un ANOVA significativo (procedimiento *protegido* de Fisher) y con pocos tratamientos.

En el ejemplo, \\(\text{LSD} = 2.086 \times 0.332 = 0.692\\).

## 2.2.3 Prueba de Tukey (diferencia honestamente significativa)

La prueba de Tukey se basa en la distribución del **rango estudentizado**.

**Definición 2.5 (Rango estudentizado).** Si \\(\bar{Y}\_1, \dots, \bar{Y}\_k\\) son independientes con distribución \\(\mathcal{N}(\mu, \sigma^2/n)\\) y \\(S^2\\) es un estimador independiente de \\(\sigma^2\\) con \\(\nu\\) grados de libertad, la variable

\\[
Q = \frac{\max\_i \bar{Y}\_i - \min\_i \bar{Y}\_i}{S/\sqrt{n}}
\\]

tiene la distribución del rango estudentizado con parámetros \\(k\\) y \\(\nu\\). Su cuantil superior \\(\alpha\\) se denota \\(q\_\alpha(k, \nu)\\) y está tabulado en el Apéndice A.

**Definición 2.6 (HSD de Tukey).** La *diferencia honestamente significativa* es

\\[
\text{HSD} = q\_\alpha(k, \nu)\sqrt{\frac{CM\_E}{n}}.
\\]

Se declara que \\(\mu\_i \neq \mu\_l\\) si \\(|\bar{Y}\_{i\cdot} - \bar{Y}\_{l\cdot}| > \text{HSD}\\).

**Proposición 2.4.** Bajo \\(H\_0: \mu\_1 = \cdots = \mu\_k\\), la prueba de Tukey tiene tasa de error por familia exactamente \\(\alpha\\) sobre las \\(\binom{k}{2}\\) comparaciones.

*Demostración.* Se comete al menos un error tipo I si y solo si alguna diferencia \\(|\bar{Y}\_{i\cdot} - \bar{Y}\_{l\cdot}|\\) supera el HSD, lo que ocurre si y solo si la mayor de ellas, que es el rango de las medias, lo supera. Bajo \\(H\_0\\) esa probabilidad es \\(\mathbb{P}(Q > q\_\alpha(k,\nu)) = \alpha\\). \\(\blacksquare\\)

En el ejemplo, \\(q\_{0.05}(4, 20) = 3.958\\) y \\(\text{HSD} = 3.958 \times \sqrt{0.330/6} = 0.929\\).

## 2.2.4 Prueba de rango múltiple de Duncan

La prueba de Duncan compara cada par de medias con un valor crítico que depende de cuántas medias quedan entre ellas en el ordenamiento. Para dos medias que abarcan \\(p\\) posiciones (incluidas ellas), el **rango mínimo significativo** es

\\[
R\_p = r\_\alpha(p, \nu)\sqrt{\frac{CM\_E}{n}}, \qquad p = 2, \dots, k,
\\]

donde \\(r\_\alpha(p, \nu)\\) son los rangos significativos de Duncan, que equivalen a \\(q\_{\alpha\_p}(p, \nu)\\) con \\(\alpha\_p = 1 - (1-\alpha)^{p-1}\\). Para el ejemplo:

| \\(p\\) | 2 | 3 | 4 |
|---|---|---|---|
| \\(r\_{0.05}(p, 20)\\) | 2.950 | 3.097 | 3.190 |
| \\(R\_p\\) | 0.692 | 0.727 | 0.748 |

El procedimiento compara primero la mayor media con la menor usando \\(R\_k\\), luego la mayor con la segunda menor usando \\(R\_{k-1}\\), y así sucesivamente. La prueba de Duncan es más potente que la de Tukey pero no controla la tasa de error por familia, por lo que su uso ha disminuido en la literatura reciente.

## 2.2.5 Prueba de Dunnett: comparación con un control

Cuando uno de los tratamientos es un **control** (por ejemplo, el método tradicional) y solo interesa comparar cada tratamiento nuevo con él, la prueba de Dunnett usa \\(k - 1\\) comparaciones en lugar de \\(\binom{k}{2}\\) y es más potente. Se declara que el tratamiento \\(i\\) difiere del control \\(c\\) si

\\[
|\bar{Y}\_{i\cdot} - \bar{Y}\_{c\cdot}| > d\_\alpha(k-1, \nu)\sqrt{\frac{2\\,CM\_E}{n}},
\\]

donde \\(d\_\alpha(k-1, \nu)\\) es el valor crítico de Dunnett. Si en el ejemplo el secado solar es el método tradicional, \\(d\_{0.05}(3, 20) = 2.54\\) y el valor crítico es \\(2.54 \times 0.332 = 0.843\\).

## 2.2.6 Resultados para el ejemplo

| Comparación | Diferencia | LSD (0.692) | Tukey (0.929) | Duncan |
|---|---|---|---|---|
| Solar − Infrarrojo | 4.433 | * | * | * (\\(R\_4 = 0.748\\)) |
| Solar − Túnel | 2.667 | * | * | * (\\(R\_3 = 0.727\\)) |
| Solar − Convección | 2.467 | * | * | * (\\(R\_2 = 0.692\\)) |
| Convección − Infrarrojo | 1.967 | * | * | * (\\(R\_3 = 0.727\\)) |
| Convección − Túnel | 0.200 | | | (\\(R\_2 = 0.692\\)) |
| Túnel − Infrarrojo | 1.767 | * | * | * (\\(R\_2 = 0.692\\)) |

El asterisco indica diferencia significativa al 5 %. Los tres métodos coinciden: convección y túnel no difieren entre sí, y todos los demás pares sí. Las medias suelen resumirse con letras, de modo que medias con una letra en común no difieren significativamente:

| Método | Media | Grupo |
|---|---|---|
| Infrarrojo | 10.233 | a |
| Túnel | 12.000 | b |
| Convección | 12.200 | b |
| Solar | 14.667 | c |

La Figura 2.2 presenta la misma agrupación sobre la recta de las medias. La barra bajo túnel y convección une las dos medias que no difieren; la escala del HSD permite comparar a ojo cada distancia entre medias con la diferencia mínima que la prueba de Tukey exige.

<figure class="figura">
<img src="../img/unidad2/tukey-agrupacion.svg" alt="Recta con las cuatro medias de humedad: infrarrojo 10.233, túnel 12.000, convección 12.200 y solar 14.667. Bajo túnel y convección una barra los une con la letra b; infrarrojo lleva la letra a y solar la c. Abajo, un segmento de referencia de longitud HSD = 0.929." width="680">
<figcaption><strong>Figura 2.2.</strong> Agrupación de Tukey del Ejemplo 2.1. Las medias unidas por una barra no difieren significativamente al 5 %; el segmento inferior mide el HSD. Generada con <code>graficas/u2_tukey.py</code>.</figcaption>
</figure>

Con la prueba de Dunnett y el secado solar como control, los tres métodos nuevos reducen significativamente la humedad residual (las tres diferencias superan 0.843).

**Conclusión práctica.** El secado por infrarrojo produce la menor humedad residual, en promedio 4.4 puntos porcentuales menos que el secado solar. La elección final debe considerar también el costo y la calidad sensorial del producto, que este experimento no midió.

## 2.2.7 ¿Qué método usar?

- Para comparar todos los pares controlando el error por familia: **Tukey**.
- Para comparar contra un control: **Dunnett**.
- Para pocas comparaciones planeadas antes de ver los datos: **LSD** o contrastes con corrección de **Bonferroni** (\\(\alpha/m\\) por comparación).
- **Duncan** aparece con frecuencia en la literatura agronómica y en el texto de Gutiérrez Pulido y De la Vara; conviene conocerla para leer esos trabajos, sabiendo que es menos conservadora que Tukey.

> **Actividad 2.2.** Con los datos del Ejemplo 2.1, construya los intervalos de confianza simultáneos de Tukey del 95 % para las seis diferencias de medias, \\((\bar{Y}\_{i\cdot} - \bar{Y}\_{l\cdot}) \pm \text{HSD}\\). Verifique que un intervalo contiene al cero si y solo si la diferencia correspondiente no es significativa.
