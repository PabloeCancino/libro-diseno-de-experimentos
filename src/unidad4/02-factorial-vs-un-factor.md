# 4.2 Experimentos factoriales frente a experimentos de un factor

## 4.2.1 La estrategia de un factor a la vez

Una práctica muy extendida en laboratorios y plantas consiste en fijar todos los factores menos uno, mover ese factor hasta encontrar su mejor nivel, dejarlo ahí y pasar al siguiente. A esta estrategia se le llama **un factor a la vez** (en inglés, *one factor at a time*, OFAT). Es intuitiva y fácil de explicar, y precisamente por eso conviene examinar con cuidado sus consecuencias.

**Ejemplo 4.2.** La planta deshidratadora trabaja a 75 °C con rebanadas de 3 mm y quiere mejorar la retención de vitamina C. El ingeniero de proceso aplica la estrategia de un factor a la vez con los valores medios del experimento completo que se analiza en la Sección 4.3:

1. Fija la temperatura en 75 °C y compara los grosores: 3 mm da 58.9 % y 5 mm da 66.8 %. Elige 5 mm.
2. Fija el grosor en 5 mm y compara las temperaturas: 55 °C da 75.1 %, 65 °C da 70.6 % y 75 °C da 66.8 %. Elige 55 °C.

La conclusión es operar a 55 °C con rebanadas de 5 mm, con una retención esperada de 75.1 %. Sin embargo, la combinación 55 °C y 3 mm, que la estrategia nunca probó, retiene 78.5 %. El procedimiento se detuvo en un punto que no es el mejor porque el mejor grosor depende de la temperatura: hay interacción, y la estrategia de un factor a la vez supone tácitamente que no la hay.

Este es el primer defecto de la estrategia: **no puede detectar interacciones** y, cuando existen, puede conducir a conclusiones equivocadas. El orden en que se mueven los factores cambia además el resultado final; si el ingeniero hubiera empezado por la temperatura con 3 mm, habría llegado a la combinación correcta, sin saber que fue cuestión de suerte.

## 4.2.2 Eficiencia del diseño factorial

El segundo defecto es menos visible: aun cuando no haya interacción, la estrategia de un factor a la vez gasta más corridas para obtener la misma precisión.

**Proposición 4.1.** Considere dos factores de dos niveles sin interacción, con observaciones independientes de varianza \\(\sigma^2\\).

(a) En un factorial \\(2^2\\) con una corrida por tratamiento (4 corridas), cada efecto principal se estima con varianza \\(\sigma^2\\).

(b) En un experimento de un factor a la vez con las tres combinaciones \\((-,-)\\), \\((+,-)\\) y \\((-,+)\\), una corrida en cada una (3 corridas), cada efecto se estima con varianza \\(2\sigma^2\\).

(c) Para que el experimento de un factor a la vez alcance la varianza \\(\sigma^2\\) necesita duplicar cada corrida, es decir, 6 corridas.

*Demostración.* (a) Con una observación por tratamiento, el efecto de \\(A\\) es

\\[
\hat{E}\_A = \frac{y\_{+-} + y\_{++}}{2} - \frac{y\_{--} + y\_{-+}}{2},
\\]

combinación lineal de cuatro observaciones independientes con coeficientes \\(\pm\tfrac12\\). Su varianza es \\(4 \cdot \tfrac14 \sigma^2 = \sigma^2\\). El mismo cálculo vale para \\(B\\).

(b) El experimento de un factor a la vez estima el efecto de \\(A\\) con \\(\hat{E}\_A = y\_{+-} - y\_{--}\\), cuya varianza es \\(\sigma^2 + \sigma^2 = 2\sigma^2\\). Lo mismo ocurre con \\(\hat{E}\_B = y\_{-+} - y\_{--}\\).

(c) Si cada combinación se corre \\(r\\) veces y se usan los promedios, \\(\operatorname{Var}(\hat{E}\_A) = 2\sigma^2/r\\), que es igual a \\(\sigma^2\\) cuando \\(r = 2\\). Se requieren entonces \\(3 \times 2 = 6\\) corridas. \\(\blacksquare\\)

En el factorial, cada observación interviene en la estimación de todos los efectos; en la estrategia de un factor a la vez, cada observación sirve a un solo factor (salvo la combinación base). La ventaja crece con el número de factores: con \\(k\\) factores de dos niveles, el factorial \\(2^k\\) estima cada efecto con varianza \\(4\sigma^2/2^k\\) usando \\(2^k\\) corridas, mientras que la estrategia de un factor a la vez necesita \\((k+1)r\\) corridas y obtiene varianza \\(2\sigma^2/r\\).

**Corolario 4.1.** Para \\(k\\) factores de dos niveles sin interacción, la razón entre el número de corridas que necesita la estrategia de un factor a la vez y el que necesita el factorial \\(2^k\\) para obtener la misma varianza de los efectos es

\\[
\frac{(k+1)\\,2^{k-1}}{2^k} = \frac{k+1}{2}.
\\]

*Demostración.* Igualando \\(2\sigma^2/r = 4\sigma^2/2^k\\) se obtiene \\(r = 2^{k-1}\\), de modo que la estrategia de un factor a la vez requiere \\((k+1)2^{k-1}\\) corridas contra \\(2^k\\) del factorial. El cociente es \\((k+1)/2\\). \\(\blacksquare\\)

Con tres factores, la estrategia de un factor a la vez necesita el doble de corridas; con cinco, el triple.

## 4.2.3 Cuándo es razonable un factor a la vez

La estrategia de un factor a la vez tiene un lugar legítimo cuando cada corrida da el resultado de inmediato y es muy barata, cuando se trata de ajustes finos alrededor de un punto de operación ya conocido, o cuando se sabe por experiencia que los factores actúan de manera independiente. Fuera de esos casos, el diseño factorial es la opción por defecto, y el resto de la unidad desarrolla sus herramientas de análisis.

> **Actividad 4.2.** Repita el Ejemplo 4.2 comenzando por la temperatura con rebanadas de 3 mm y luego variando el grosor. ¿A qué combinación llega? ¿Qué le dice esto sobre la dependencia del resultado respecto del orden en que se mueven los factores?
