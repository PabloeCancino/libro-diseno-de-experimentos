# 4.5 El diseño factorial general

## 4.5.1 Modelo con \\(k\\) factores

Las Secciones 4.3 y 4.4 se generalizan sin cambios de fondo a \\(k\\) factores \\(A\_1, \dots, A\_k\\) con \\(a\_1, \dots, a\_k\\) niveles y \\(n\\) réplicas. El modelo de efectos fijos contiene la gran media, un término para cada efecto principal y un término para cada interacción entre cualquier subconjunto de dos o más factores. Como hay \\(2^k - 1\\) subconjuntos no vacíos de factores, el modelo tiene \\(2^k - 1\\) efectos:

\\[
\binom{k}{1} \text{ efectos principales}, \quad \binom{k}{2} \text{ interacciones dobles}, \quad \dots, \quad \binom{k}{k} = 1 \text{ interacción de orden } k.
\\]

Con cuatro factores hay 4 efectos principales, 6 interacciones dobles, 4 triples y 1 cuádruple: 15 filas en la tabla de ANOVA antes del error.

## 4.5.2 Reglas para la tabla de análisis

Las tres reglas siguientes permiten escribir la tabla de cualquier factorial completo balanceado de efectos fijos.

**Regla 1 (grados de libertad).** Los grados de libertad de un efecto son el producto de \\((a\_i - 1)\\) sobre los factores que lo forman. El error tiene \\(a\_1 a\_2 \cdots a\_k (n - 1)\\) grados de libertad.

**Regla 2 (suma de cuadrados).** La suma de cuadrados de un efecto se obtiene con los totales de las combinaciones de los factores que lo forman, dividiendo cada total al cuadrado entre el número de observaciones que suma, restando el término de corrección \\(Y^2/N\\) y restando las sumas de cuadrados de todos los efectos contenidos en él.

**Regla 3 (cuadrados medios esperados).** El cuadrado medio esperado de un efecto es \\(\sigma^2\\) más el número de observaciones que forman cada total del efecto multiplicado por la suma de los cuadrados de los parámetros del efecto, dividida entre sus grados de libertad. Todos los efectos se prueban contra \\(CM\_E\\).

*Justificación.* La Regla 1 resulta de contar parámetros libres: un efecto que involucra los factores \\(A\_i\\) y \\(A\_j\\) tiene \\(a\_i a\_j\\) parámetros sujetos a \\(a\_i + a\_j - 1\\) restricciones independientes, de modo que quedan \\(a\_i a\_j - a\_i - a\_j + 1 = (a\_i - 1)(a\_j - 1)\\), y el argumento se extiende por inducción. Las Reglas 2 y 3 generalizan los Teoremas 4.1 y 4.2: cada efecto es una proyección ortogonal de los datos sobre un subespacio de la dimensión dada por la Regla 1, y los subespacios de efectos distintos son mutuamente ortogonales en un diseño balanceado. \\(\blacksquare\\)

**Ejemplo 4.5.** Un estudio de rehidratación del mango deshidratado cruza la variedad (Ataulfo, Tommy, Kent: 3 niveles), el tiempo de inmersión (10, 20, 30 y 40 min: 4 niveles) y la temperatura del agua (fría o tibia: 2 niveles), con \\(n = 2\\). Hay \\(3 \times 4 \times 2 = 24\\) tratamientos y 48 corridas. La tabla de grados de libertad es

| Fuente | gl |
|---|---|
| Variedad (\\(V\\)) | 2 |
| Tiempo (\\(T\\)) | 3 |
| Agua (\\(W\\)) | 1 |
| \\(VT\\) | 6 |
| \\(VW\\) | 2 |
| \\(TW\\) | 3 |
| \\(VTW\\) | 6 |
| Error | \\(24(2 - 1) = 24\\) |
| Total | 47 |

Por la Regla 3, \\(\mathbb{E}[CM\_V] = \sigma^2 + 16\sum\tau\_i^2/2\\), porque cada total de variedad suma \\(4 \times 2 \times 2 = 16\\) observaciones.

## 4.5.3 Consideraciones prácticas

*El número de corridas crece muy rápido.* Seis factores con tres niveles y dos réplicas exigen \\(2 \times 3^6 = 1458\\) corridas. Por eso, en las etapas de exploración se usan factores con dos niveles y diseños fraccionados (Unidad 5), y los factoriales completos con más niveles se reservan para pocos factores ya identificados como importantes.

*Factores cuantitativos.* Si un factor cuantitativo tiene tres o más niveles igualmente espaciados, su suma de cuadrados se puede descomponer en componentes lineal, cuadrática, etcétera, mediante polinomios ortogonales. Con la temperatura del Ejemplo 4.3 los coeficientes de los contrastes lineal y cuadrático son \\((-1, 0, 1)\\) y \\((1, -2, 1)\\). Esta descomposición es el puente hacia la metodología de superficie de respuesta.

*Datos desbalanceados.* Cuando se pierden corridas, las sumas de cuadrados de la Regla 2 dejan de ser ortogonales y su resultado depende del orden en que se ajustan los efectos. Se usan entonces sumas de cuadrados de tipo II o III, como en la Sección 3.4.2. Las de tipo II respetan el principio de jerarquía y son la opción recomendada cuando la interacción no es significativa.

*Bloques.* Si las corridas no se pueden hacer en condiciones homogéneas, el factorial se corre en bloques, por ejemplo una réplica completa por día. El modelo agrega un término de bloque sin interacciones con los factores, igual que en el DBCA.

## 4.5.4 La escala de la respuesta y la interacción

La Sección 2.3.9 advirtió que una transformación puede hacer aparecer o desaparecer una interacción. El caso más importante es el de los efectos multiplicativos.

**Proposición 4.2.** Si las medias de celda de un factorial de dos factores son de la forma \\(\mu\_{ij} = \theta\\,\alpha\_i\\,\beta\_j\\) con \\(\theta, \alpha\_i, \beta\_j > 0\\), entonces en la escala original hay interacción salvo que todos los \\(\alpha\_i\\) o todos los \\(\beta\_j\\) sean iguales, y en la escala logarítmica la interacción es nula.

*Demostración.* En la escala original, el efecto de pasar de \\(B = j\\) a \\(B = j'\\) con \\(A = i\\) es \\(\theta\alpha\_i(\beta\_{j'} - \beta\_j)\\), que depende de \\(i\\) salvo que \\(\beta\_{j'} = \beta\_j\\) o que los \\(\alpha\_i\\) sean todos iguales. En la escala logarítmica, \\(\ln\mu\_{ij} = \ln\theta + \ln\alpha\_i + \ln\beta\_j\\) es la suma de una constante, un efecto de \\(A\\) y un efecto de \\(B\\), que es el modelo sin interacción. \\(\blacksquare\\)

En la práctica, una interacción que tiene la forma de abanico, con efectos de un factor proporcionales al nivel del otro, sugiere analizar \\(\ln y\\). Si la interacción desaparece en esa escala, el modelo aditivo en logaritmos es más sencillo y se interpreta en términos de cambios porcentuales. A una interacción de este tipo se le llama **removible**. Una interacción en la que las líneas de la gráfica se cruzan no es removible con ninguna transformación monótona, porque el orden de los niveles de un factor cambia según el nivel del otro.

> **Actividad 4.5.** Escriba la tabla de grados de libertad y los cuadrados medios esperados de un factorial \\(2 \times 3 \times 3 \times 2\\) con \\(n = 3\\). ¿Cuántas corridas requiere? ¿Cuántas filas tiene la tabla de ANOVA? Además, construya una tabla de medias de celda de un factorial \\(2 \times 3\\) que cumpla la Proposición 4.2, dibuje su gráfica de interacción en las escalas original y logarítmica, y explique la diferencia.
