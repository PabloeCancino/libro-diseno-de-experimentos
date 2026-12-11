# 4.1 Conceptos básicos en diseños factoriales

## 4.1.1 Experimentos con varios factores

Las Unidades 2 y 3 estudiaron un solo factor de interés. En la mayoría de los problemas reales la respuesta depende de varios factores a la vez: la retención de vitamina C en el mango deshidratado depende de la temperatura del aire, del grosor de la rebanada, del tiempo de proceso y de los pretratamientos.

**Definición 4.1 (Diseño factorial completo).** Un *diseño factorial completo* con factores \\(A, B, C, \dots\\) de \\(a, b, c, \dots\\) niveles prueba todas las \\(a \times b \times c \times \cdots\\) combinaciones de niveles. Cada combinación es un tratamiento. Si cada tratamiento se corre \\(n\\) veces, el experimento tiene \\(N = abc\cdots n\\) corridas, que se ejecutan en orden aleatorio.

Un factorial con dos factores de 3 y 2 niveles se llama factorial \\(3 \times 2\\); con tres factores de dos niveles, factorial \\(2 \times 2 \times 2\\) o \\(2^3\\).

## 4.1.2 Efectos principales

Consideremos el caso más simple, dos factores \\(A\\) y \\(B\\) con dos niveles cada uno, bajo (\\(-\\)) y alto (\\(+\\)). Sea \\(\bar{y}\_{A^+B^-}\\) la respuesta media con \\(A\\) en su nivel alto y \\(B\\) en el bajo, y análogamente para las otras tres combinaciones.

**Definición 4.2 (Efecto principal).** El *efecto principal* de un factor es el cambio en la respuesta media al pasar el factor de su nivel bajo al alto, promediado sobre los niveles de los demás factores:

\\[
\text{Efecto}(A) = \frac{\bar{y}\_{A^+B^-} + \bar{y}\_{A^+B^+}}{2} - \frac{\bar{y}\_{A^-B^-} + \bar{y}\_{A^-B^+}}{2}.
\\]

El efecto de \\(B\\) se define de manera análoga.

## 4.1.3 Interacción

**Definición 4.3 (Interacción).** Dos factores *interactúan* cuando el efecto de uno depende del nivel del otro. La interacción \\(AB\\) se mide como la mitad de la diferencia entre el efecto de \\(A\\) con \\(B\\) alto y el efecto de \\(A\\) con \\(B\\) bajo:

\\[
\text{Efecto}(AB) = \frac{1}{2}\left[(\bar{y}\_{A^+B^+} - \bar{y}\_{A^-B^+}) - (\bar{y}\_{A^+B^-} - \bar{y}\_{A^-B^-})\right].
\\]

La definición es simétrica: intercambiando los papeles de \\(A\\) y \\(B\\) se obtiene la misma cantidad.

**Ejemplo 4.1.** En un estudio preliminar se registraron las siguientes medias de retención de vitamina C (%):

| | Grosor 3 mm (\\(B^-\\)) | Grosor 5 mm (\\(B^+\\)) |
|---|---|---|
| 55 °C (\\(A^-\\)) | 78.5 | 75.1 |
| 75 °C (\\(A^+\\)) | 58.9 | 66.8 |

Entonces

\\[
\text{Efecto}(A) = \frac{58.9 + 66.8}{2} - \frac{78.5 + 75.1}{2} = -14.0, \qquad
\text{Efecto}(B) = \frac{75.1 + 66.8}{2} - \frac{78.5 + 58.9}{2} = 2.25,
\\]

\\[
\text{Efecto}(AB) = \frac{1}{2}\left[(66.8 - 75.1) - (58.9 - 78.5)\right] = 5.65.
\\]

Aumentar la temperatura reduce la retención, pero la reducción es de 19.6 puntos con rebanadas delgadas y solo de 8.3 con rebanadas gruesas. El efecto principal del grosor es pequeño, y sin embargo el grosor importa mucho a 75 °C. Esta es la lección central de la unidad: **cuando hay interacción, los efectos principales no cuentan toda la historia**.

## 4.1.4 Gráficas de interacción

La **gráfica de interacción** coloca los niveles de un factor en el eje horizontal y dibuja una línea por cada nivel del otro factor, uniendo las respuestas medias. Líneas paralelas indican ausencia de interacción; líneas con pendientes distintas, interacción; líneas que se cruzan, interacción fuerte, en la que el factor puede invertir su efecto.

Con los datos del Ejemplo 4.1 (Figura 4.1), la línea de 3 mm baja de 78.5 a 58.9 y la de 5 mm baja de 75.1 a 66.8. A 55 °C la rebanada delgada retiene más vitamina; a 75 °C ocurre lo contrario. Las líneas se cruzan, y por eso ninguna afirmación del tipo «el grosor de 3 mm es mejor» es válida sin decir a qué temperatura.

<figure class="figura">
<img src="../img/unidad4/interaccion-vitc.svg" alt="Gráfica de interacción con la temperatura en el eje horizontal (55 y 75 °C) y la retención de vitamina C en el vertical. La línea de 3 mm baja de 78.5 a 58.9; la de 5 mm baja de 75.1 a 66.8. Las dos líneas se cruzan entre las dos temperaturas." width="560">
<figcaption><strong>Figura 4.1.</strong> Gráfica de interacción del Ejemplo 4.1. Las líneas se cruzan: el grosor que conviene depende de la temperatura. Generada con <code>graficas/u4_interaccion_vitc.py</code> a partir de las medias de celda de <code>datos/u4_vitc_temp_grosor.csv</code>.</figcaption>
</figure>

En el laboratorio (Sección 4.7) se construyen estas gráficas con `statsmodels`.

## 4.1.5 Ventajas del diseño factorial

1. **Detecta interacciones**, que ningún experimento de un factor a la vez puede revelar.
2. **Es eficiente**: cada observación sirve para estimar todos los efectos, como se demuestra en la Sección 4.2.
3. **Amplía la validez de las conclusiones**: el efecto de cada factor se estudia en varias condiciones de los otros, y no en una sola.

> **Actividad 4.1.** Invente una tabla de medias de un factorial \\(2 \times 2\\) en la que el efecto principal de \\(A\\) sea cero y, sin embargo, \\(A\\) tenga un efecto grande en cada nivel de \\(B\\). Dibuje su gráfica de interacción.
