# 2.4 Elección del tamaño de la muestra

Decidir cuántas réplicas usar es una de las decisiones más importantes del diseño. Con pocas réplicas el experimento puede no detectar diferencias reales; con demasiadas se desperdician recursos. La herramienta para decidir es la **potencia** de la prueba \\(F\\).

## 2.4.1 Errores tipo I y II, potencia

En la prueba de \\(H\_0: \tau\_1 = \cdots = \tau\_k = 0\\) hay dos errores posibles:

- **Error tipo I:** rechazar \\(H\_0\\) cuando es cierta. Su probabilidad es \\(\alpha\\), que el investigador fija.
- **Error tipo II:** no rechazar \\(H\_0\\) cuando es falsa. Su probabilidad, \\(\beta\\), depende de qué tan falsa sea \\(H\_0\\), de \\(\sigma^2\\), de \\(\alpha\\) y del número de réplicas.

**Definición 2.8 (Potencia).** La *potencia* de la prueba es \\(1 - \beta = \mathbb{P}(\text{rechazar } H\_0 \mid H\_0 \text{ es falsa})\\), la probabilidad de detectar una diferencia que sí existe.

## 2.4.2 Distribución de F bajo la alternativa

**Teorema 2.6.** Bajo el modelo de la Definición 2.2 con diseño balanceado, el estadístico \\(F\_0 = CM\_{Trat}/CM\_E\\) tiene distribución \\(F\\) **no central** con \\(k - 1\\) y \\(N - k\\) grados de libertad y parámetro de no centralidad

\\[
\lambda = \frac{n\sum\_{i=1}^k \tau\_i^2}{\sigma^2}.
\\]

Cuando \\(H\_0\\) es cierta, \\(\lambda = 0\\) y se recupera la distribución \\(F\\) central del Teorema 2.3. La potencia es entonces

\\[
1 - \beta = \mathbb{P}\left(F'\_{k-1,\\, N-k}(\lambda) > F\_{\alpha,\\, k-1,\\, N-k}\right),
\\]

que crece con \\(\lambda\\) y, por lo tanto, con \\(n\\) y con la magnitud de los efectos, y decrece con \\(\sigma^2\\). La demostración del teorema se da en la Sección 2.5 (Corolario 2.2).

Los textos clásicos presentan esta relación en las **curvas de operación característica**, que grafican \\(\beta\\) contra el parámetro \\(\Phi = \sqrt{\lambda/k}\\) para distintos grados de libertad. Hoy es más directo calcular la potencia con la distribución \\(F\\) no central disponible en `scipy.stats.ncf`.

## 2.4.3 Especificar la diferencia que interesa detectar

Para usar el Teorema 2.6 hay que proponer valores de los \\(\tau\_i\\), lo que en la práctica es difícil. Una alternativa es especificar la **diferencia mínima \\(D\\) entre dos medias** que se considera de importancia práctica y usar la configuración menos favorable.

**Proposición 2.7.** Si \\(\sum\_i \tau\_i = 0\\) y \\(\max\_i \tau\_i - \min\_i \tau\_i = D\\), entonces \\(\sum\_{i=1}^k \tau\_i^2 \ge D^2/2\\), con igualdad cuando un efecto vale \\(D/2\\), otro \\(-D/2\\) y los demás son cero.

*Demostración.* Sean \\(\tau\_a = \max\_i\tau\_i\\) y \\(\tau\_b = \min\_i\tau\_i\\), con \\(\tau\_a - \tau\_b = D\\). Entonces \\(\sum\_i \tau\_i^2 \ge \tau\_a^2 + \tau\_b^2\\). Como \\(\tau\_a^2 + \tau\_b^2 = \frac{1}{2}\left[(\tau\_a - \tau\_b)^2 + (\tau\_a + \tau\_b)^2\right] \ge \frac{D^2}{2}\\), se obtiene la cota. La igualdad exige \\(\tau\_a + \tau\_b = 0\\) y \\(\tau\_i = 0\\) para los demás índices, configuración que cumple \\(\sum\_i\tau\_i = 0\\). \\(\blacksquare\\)

Así, si se calcula \\(n\\) con \\(\lambda = nD^2/(2\sigma^2)\\), la potencia obtenida es la mínima garantizada para cualquier configuración de medias en la que dos de ellas difieran en \\(D\\).

## 2.4.4 Ejemplo

**Ejemplo 2.3.** El laboratorio del Ejemplo 2.1 planea repetir el estudio con cuatro nuevos métodos de deshidratado. Un experimento previo indica \\(\sigma^2 \approx 0.35\\). Se considera importante detectar una diferencia de \\(D = 1\\) punto porcentual de humedad entre dos métodos, con \\(\alpha = 0.05\\) y potencia de al menos 0.80. ¿Cuántas charolas se necesitan por método?

Con \\(k = 4\\), el parámetro de no centralidad es \\(\lambda = n(1)^2/(2 \times 0.35) = 1.4286\\,n\\). Calculando la potencia para valores crecientes de \\(n\\):

| \\(n\\) | \\(\lambda\\) | gl error | \\(F\_{0.05,\\,3,\\,4(n-1)}\\) | Potencia |
|---|---|---|---|---|
| 5 | 7.14 | 16 | 3.239 | 0.489 |
| 6 | 8.57 | 20 | 3.098 | 0.594 |
| 7 | 10.00 | 24 | 3.009 | 0.684 |
| 8 | 11.43 | 28 | 2.947 | 0.758 |
| 9 | 12.86 | 32 | 2.901 | 0.818 |

Se necesitan \\(n = 9\\) charolas por método, 36 en total. Note que el experimento original, con \\(n = 6\\), solo tenía una probabilidad de 0.59 de detectar una diferencia de un punto; si detectó diferencias fue porque las reales eran mucho mayores.

La Figura 2.5 muestra la curva completa. La potencia crece rápido al principio y cada vez más despacio: de \\(n = 2\\) a \\(n = 6\\) gana 0.46, y de \\(n = 9\\) a \\(n = 15\\) solo 0.16, que son los rendimientos decrecientes del Corolario 1.2.

<figure class="figura">
<img src="../img/unidad2/potencia-replicas.svg" alt="Curva creciente y cóncava de la potencia contra el número de réplicas por método, de n = 2 (0.13) a n = 15 (0.98). Una línea horizontal marca 0.80. El punto n = 6, el experimento original, tiene potencia 0.594; el punto n = 9 es el primero que supera 0.80, con 0.818." width="640">
<figcaption><strong>Figura 2.5.</strong> Potencia de la prueba \(F\) del Ejemplo 2.3 contra el número de réplicas por método (\(k = 4\), \(\sigma^2 = 0.35\), \(D = 1\), \(\alpha = 0.05\)). Generada con <code>graficas/u2_potencia.py</code>.</figcaption>
</figure>

```python
import scipy.stats as st

k, sigma2, D, alpha = 4, 0.35, 1.0, 0.05
for n in range(2, 15):
    lam = n * D**2 / (2 * sigma2)
    gl_error = k * (n - 1)
    f_crit = st.f.ppf(1 - alpha, k - 1, gl_error)
    potencia = st.ncf.sf(f_crit, k - 1, gl_error, lam)
    print(f"n = {n:2d}   potencia = {potencia:.3f}")
    if potencia >= 0.80:
        break
```

## 2.4.5 Recomendaciones

- El valor de \\(\sigma^2\\) es la pieza más incierta. Conviene obtenerlo de un experimento piloto, de estudios anteriores o de la experiencia con el proceso, y usar un valor conservador (mayor).
- \\(D\\) debe fijarse con criterios del problema, no estadísticos: ¿qué diferencia cambiaría una decisión?
- Si el \\(n\\) resultante es inalcanzable, hay que replantear: aumentar \\(D\\), reducir \\(\sigma^2\\) con bloques o mejor control del proceso, o reducir el número de tratamientos.

> **Actividad 2.4.** Repita el cálculo del Ejemplo 2.3 para potencias de 0.90 y 0.95. Grafique el número de réplicas necesarias contra \\(D\\) para \\(D \in [0.5, 2]\\) con potencia 0.80. ¿Cómo cambia \\(n\\) cuando \\(D\\) se reduce a la mitad?
