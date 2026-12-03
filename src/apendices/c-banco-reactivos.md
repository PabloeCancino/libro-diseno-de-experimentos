# Apéndice C. Banco de reactivos resueltos (CBIMAT-264)

Este apéndice reúne reactivos de opción múltiple elaborados conforme a los contenidos de la unidad de aprendizaje Diseño de Experimentos (CBIMAT-264) del Plan de Estudios de la Licenciatura en Matemáticas (PALMAT) de la Universidad Autónoma de Nayarit. Cada reactivo incluye su solución y el análisis de los distractores: el razonamiento equivocado que conduce a cada opción incorrecta. Ese análisis es la parte más útil para el estudio, porque muestra los errores que se cometen con más frecuencia.

La clave de cada reactivo indica la unidad y el número: DE-U2-03 es el tercer reactivo de la Unidad 2. Al final de cada uno se señala la sección del libro donde se estudia el tema.

---

## Unidad 1. Introducción al diseño de experimentos

### C.1 Reactivo DE-U1-01: Unidad experimental

**Enunciado.** Para comparar tres fertilizantes se preparan 12 macetas con cuatro plántulas cada una. Cada fertilizante se asigna al azar a cuatro macetas y, al cabo de un mes, se mide la altura de cada plántula. ¿Cuál es la unidad experimental?

- A) Cada plántula.
- **B) Cada maceta.** *(opción correcta)*
- C) Cada fertilizante.
- D) El conjunto de las 48 plántulas.

**Solución.** La unidad experimental es la unidad a la que se asigna el tratamiento de manera independiente. El fertilizante se aplica a la maceta completa, y las cuatro plántulas de una maceta reciben necesariamente el mismo tratamiento. Hay entonces 12 unidades experimentales y cuatro réplicas por tratamiento.

**Análisis de distractores.**
- *A)* Confunde la unidad experimental con la unidad de medición. Tomar las 48 plántulas como réplicas independientes es el error llamado **pseudorreplicación**: subestima el error experimental, porque las plántulas de una misma maceta comparten condiciones.
- *C)* El fertilizante es el factor (o sus niveles, los tratamientos), no la unidad sobre la que se aplica.
- *D)* Es el material experimental completo, no una unidad.

*Sección 1.2.*

---

### C.2 Reactivo DE-U1-02: Propósito de la aleatorización

**Enunciado.** ¿Cuál es el propósito principal de asignar los tratamientos al azar?

- A) Reducir la varianza del error experimental.
- B) Garantizar que los datos sigan una distribución normal.
- **C) Evitar que factores no controlados favorezcan sistemáticamente a algún tratamiento y dar validez a la inferencia.** *(opción correcta)*
- D) Hacer innecesarias las réplicas.

**Solución.** La aleatorización hace que las variables no controladas se repartan entre los tratamientos sin un patrón, de modo que su efecto pasa al error en lugar de confundirse con el efecto de los tratamientos. Además, justifica el cálculo de probabilidades en el que descansan las pruebas de hipótesis.

**Análisis de distractores.**
- *A)* La aleatorización no reduce el error; lo vuelve aleatorio. Reducir el error es el propósito del **bloqueo**.
- *B)* La normalidad es un supuesto sobre la distribución del error; la aleatorización no la produce.
- *D)* Sin réplicas no hay manera de estimar el error, con o sin aleatorización.

*Sección 1.5.*

---

### C.3 Reactivo DE-U1-03: Varianza de la media de un tratamiento

**Enunciado.** Si la varianza del error experimental es \\(\sigma^2 = 9\\) y cada tratamiento se replica \\(n = 4\\) veces, ¿cuál es la varianza de la media muestral de un tratamiento?

- A) 1.5
- B) 9
- C) 0.5625
- **D) 2.25** *(opción correcta)*

**Solución.** Las réplicas son independientes, de modo que \\(\operatorname{Var}(\bar{Y}\_{i\cdot}) = \sigma^2/n = 9/4 = 2.25\\).

**Análisis de distractores.**
- *A)* Es el **error estándar** \\(\sigma/\sqrt{n} = 3/2\\), que es la raíz de la varianza pedida.
- *B)* Es la varianza de una sola observación; ignora el efecto de promediar.
- *C)* Divide entre \\(n^2\\) en lugar de \\(n\\): \\(9/16\\).

*Sección 1.5 (Proposición 1.1).*

---

### C.4 Reactivo DE-U1-04: Número de asignaciones aleatorias

**Enunciado.** Se tienen seis unidades experimentales y tres tratamientos, cada uno con dos réplicas. ¿Cuántas asignaciones distintas de tratamientos a unidades hay?

- **A) 90** *(opción correcta)*
- B) 720
- C) 15
- D) 6

**Solución.** Es el número de maneras de repartir seis unidades en tres grupos etiquetados de tamaño dos:

\\[
\frac{6!}{2!\\,2!\\,2!} = \frac{720}{8} = 90.
\\]

**Análisis de distractores.**
- *B)* Es \\(6!\\), que cuenta como distintas las asignaciones que solo intercambian dos unidades del mismo tratamiento.
- *C)* Es \\(\binom{6}{2}\\), que solo elige las unidades del primer tratamiento.
- *D)* Es \\(3!\\), el número de órdenes de los tratamientos.

*Sección 1.5 (Proposición 1.3).*

---

## Unidad 2. Experimentos con un solo factor

### C.5 Reactivo DE-U2-01: Grados de libertad del error

**Enunciado.** En un diseño completamente al azar con cinco tratamientos y cuatro réplicas cada uno, ¿cuántos grados de libertad tiene el error?

- A) 19
- B) 4
- **C) 15** *(opción correcta)*
- D) 16

**Solución.** Con \\(N = 20\\) observaciones y \\(k = 5\\) tratamientos, el error tiene \\(N - k = 15\\) grados de libertad: cada tratamiento aporta \\(n - 1 = 3\\).

**Análisis de distractores.**
- *A)* Son los grados de libertad totales, \\(N - 1\\).
- *B)* Son los grados de libertad de los tratamientos, \\(k - 1\\).
- *D)* Resta \\(k - 1\\) en lugar de \\(k\\): \\(20 - 4\\).

*Sección 2.1.*

---

### C.6 Reactivo DE-U2-02: Estadístico F

**Enunciado.** En un DCA con \\(k = 4\\) tratamientos y \\(N = 24\\) observaciones se obtuvo \\(SC\_{Trat} = 60\\) y \\(SC\_E = 40\\). ¿Cuánto vale \\(F\_0\\)?

- A) 1.5
- **B) 10** *(opción correcta)*
- C) 9
- D) 0.1

**Solución.** \\(CM\_{Trat} = 60/(4 - 1) = 20\\) y \\(CM\_E = 40/(24 - 4) = 2\\), de modo que \\(F\_0 = 20/2 = 10\\).

**Análisis de distractores.**
- *A)* Divide las sumas de cuadrados sin pasar a cuadrados medios.
- *C)* Usa \\(k\\) y \\(N\\) como grados de libertad: \\((60/4)/(40/24) = 15/1.667 = 9\\).
- *D)* Invierte el cociente: \\(CM\_E/CM\_{Trat}\\).

*Sección 2.1 (Teorema 2.3).*

---

### C.7 Reactivo DE-U2-03: Diferencia honestamente significativa

**Enunciado.** En el Ejemplo 2.1 se tiene \\(k = 4\\), \\(n = 6\\), \\(CM\_E = 0.330\\) con 20 grados de libertad y \\(q\_{0.05}(4, 20) = 3.96\\). ¿Cuál es el HSD de Tukey?

- A) 1.313
- B) 0.692
- C) 0.218
- **D) 0.929** *(opción correcta)*

**Solución.** \\(HSD = q\_{0.05}(4, 20)\sqrt{CM\_E/n} = 3.96\sqrt{0.330/6} = 3.96 \times 0.2345 = 0.929\\).

**Análisis de distractores.**
- *A)* Usa \\(\sqrt{2\\,CM\_E/n}\\), la fórmula del error estándar de una diferencia, con el cuantil del rango estudentizado. Esa combinación duplica la corrección, porque \\(q\\) ya está definido sobre el rango de medias.
- *B)* Es la LSD de Fisher, \\(t\_{0.025,\\,20}\sqrt{2\\,CM\_E/n}\\), que no controla la tasa de error por familia.
- *C)* Olvida la raíz cuadrada: \\(3.96 \times 0.330/6\\).

*Sección 2.2 (Definición 2.6).*

---

### C.8 Reactivo DE-U2-04: Lectura de la prueba de Levene

**Enunciado.** Después de un ANOVA de un factor, la prueba de Levene da un valor \\(p = 0.01\\). ¿Qué se concluye?

- **A) Hay evidencia de que las varianzas de los tratamientos son distintas; conviene revisar una transformación o un método robusto.** *(opción correcta)*
- B) Los residuos no tienen distribución normal.
- C) Las medias de los tratamientos son distintas.
- D) El experimento no se aleatorizó correctamente.

**Solución.** La hipótesis nula de la prueba de Levene es la igualdad de varianzas. Un valor \\(p\\) pequeño la rechaza y pone en duda el supuesto de varianza constante del ANOVA.

**Análisis de distractores.**
- *B)* La normalidad se juzga con la gráfica de probabilidad normal o con la prueba de Shapiro–Wilk.
- *C)* La igualdad de medias es la hipótesis del ANOVA, no la de Levene.
- *D)* Ninguna prueba sobre los residuos verifica la aleatorización, que es una propiedad del procedimiento.

*Sección 2.3.*

---

### C.9 Reactivo DE-U2-05: Tamaño de muestra y potencia

**Enunciado.** En un DCA balanceado, ¿qué ocurre con el parámetro de no centralidad \\(\lambda\\) de la distribución de \\(F\_0\\) si se duplica el número de réplicas \\(n\\) y todo lo demás se mantiene?

- A) Se reduce a la mitad.
- B) No cambia, porque depende solo de los efectos \\(\tau\_i\\).
- **C) Se duplica, y la potencia de la prueba aumenta.** *(opción correcta)*
- D) Se cuadruplica.

**Solución.** \\(\lambda = n\sum\_i\tau\_i^2/\sigma^2\\) es proporcional a \\(n\\). Al duplicar \\(n\\) se duplica \\(\lambda\\); además crecen los grados de libertad del error y baja el valor crítico, de modo que la potencia aumenta.

**Análisis de distractores.**
- *A)* Confunde \\(\lambda\\) con la varianza de una media, que sí se reduce a la mitad.
- *B)* Olvida que \\(\lambda\\) también depende de \\(n\\) y de \\(\sigma^2\\).
- *D)* Supone, sin fundamento, una dependencia cuadrática.

*Sección 2.4 (Teorema 2.5).*

---

## Unidad 3. Diseños de bloques

### C.10 Reactivo DE-U3-01: Grados de libertad en un DBCA

**Enunciado.** En un diseño de bloques completos al azar con cuatro tratamientos y seis bloques, los grados de libertad del error son:

- A) 20
- **B) 15** *(opción correcta)*
- C) 18
- D) 23

**Solución.** \\((k - 1)(b - 1) = 3 \times 5 = 15\\).

**Análisis de distractores.**
- *A)* Es \\(N - k = 24 - 4\\), el error de un DCA, que no descuenta los bloques.
- *C)* Es \\(N - b = 24 - 6\\), que descuenta los bloques pero no los tratamientos.
- *D)* Son los grados de libertad totales.

*Sección 3.1.*

---

### C.11 Reactivo DE-U3-02: Eficiencia relativa

**Enunciado.** Al analizar un experimento en bloques se obtuvo una eficiencia relativa del DBCA respecto del DCA de 3.96. ¿Cómo se interpreta?

- A) El DBCA detecta diferencias 3.96 veces mayores.
- B) Los bloques explican el 96 % de la variabilidad.
- C) El DCA habría sido 3.96 veces más preciso.
- **D) Un DCA habría necesitado cerca de cuatro veces más réplicas para lograr la misma precisión.** *(opción correcta)*

**Solución.** La eficiencia relativa es el cociente entre el error que tendría el DCA y el error del DBCA. Como la varianza de una media es inversamente proporcional al número de réplicas, una eficiencia de 3.96 equivale a multiplicar por 3.96 las réplicas del DCA.

**Análisis de distractores.**
- *A)* La eficiencia compara varianzas, no tamaños de las diferencias detectables.
- *B)* Lee el número como un porcentaje de varianza explicada, que es otra cantidad.
- *C)* Invierte el sentido de la comparación.

*Sección 3.1.*

---

### C.12 Reactivo DE-U3-03: Error en el cuadro latino

**Enunciado.** En un diseño en cuadro latino de orden \\(p = 5\\), ¿cuántos grados de libertad tiene el error?

- **A) 12** *(opción correcta)*
- B) 16
- C) 20
- D) 24

**Solución.** Hay \\(p^2 - 1 = 24\\) grados de libertad totales, y renglones, columnas y tratamientos usan \\(p - 1 = 4\\) cada uno. Quedan \\(24 - 12 = 12 = (p - 1)(p - 2)\\).

**Análisis de distractores.**
- *B)* Es \\((p - 1)^2\\), que solo descuenta renglones y columnas, como si no hubiera tratamientos.
- *C)* Descuenta un solo factor: \\(24 - 4\\).
- *D)* Son los grados de libertad totales.

*Sección 3.2.*

---

### C.13 Reactivo DE-U3-04: Cuadro grecolatino

**Enunciado.** En un diseño en cuadro grecolatino de orden 4, ¿cuántos grados de libertad le quedan al error?

- A) 6
- B) 9
- **C) 3** *(opción correcta)*
- D) 12

**Solución.** Con \\(p^2 - 1 = 15\\) grados de libertad totales y cuatro factores (renglones, columnas, letras latinas y letras griegas) de \\(p - 1 = 3\\) grados cada uno, quedan \\(15 - 12 = 3 = (p - 1)(p - 3)\\).

**Análisis de distractores.**
- *A)* Es el error del cuadro latino de orden 4, \\((p - 1)(p - 2)\\).
- *B)* Descuenta solo dos factores.
- *D)* Es la suma de los grados de libertad de los cuatro factores.

*Sección 3.3.*

---

## Unidad 4. Diseños factoriales

### C.14 Reactivo DE-U4-01: Gráfica de interacción

**Enunciado.** En la gráfica de interacción de un factorial \\(2 \times 3\\), las dos líneas son prácticamente paralelas. ¿Qué se concluye?

- A) Ninguno de los dos factores tiene efecto.
- **B) No hay evidencia de interacción; el efecto de un factor es el mismo en todos los niveles del otro.** *(opción correcta)*
- C) La interacción es fuerte.
- D) Los efectos principales no pueden interpretarse.

**Solución.** Líneas paralelas significan que la diferencia entre los niveles de un factor es la misma en cada nivel del otro, que es la definición de ausencia de interacción.

**Análisis de distractores.**
- *A)* Las líneas pueden ser paralelas y estar muy separadas, o tener mucha pendiente: los efectos principales pueden ser grandes.
- *C)* Una interacción fuerte se ve como líneas con pendientes distintas o que se cruzan.
- *D)* Es al revés: sin interacción, los efectos principales se interpretan directamente.

*Sección 4.1.*

---

### C.15 Reactivo DE-U4-02: Grados de libertad en un factorial

**Enunciado.** Un factorial \\(3 \times 4\\) con tres réplicas tiene, para el error:

- A) 35 grados de libertad
- B) 6 grados de libertad
- C) 36 grados de libertad
- **D) 24 grados de libertad** *(opción correcta)*

**Solución.** \\(ab(n - 1) = 12 \times 2 = 24\\).

**Análisis de distractores.**
- *A)* Son los grados de libertad totales, \\(abn - 1\\).
- *B)* Son los de la interacción, \\((a - 1)(b - 1)\\).
- *C)* Es el número de corridas.

*Sección 4.3.*

---

### C.16 Reactivo DE-U4-03: Efecto principal en un \\(2 \times 2\\)

**Enunciado.** En un factorial \\(2 \times 2\\) las medias fueron \\(\bar{y}\_{A^-B^-} = 20\\), \\(\bar{y}\_{A^+B^-} = 30\\), \\(\bar{y}\_{A^-B^+} = 25\\) y \\(\bar{y}\_{A^+B^+} = 45\\). ¿Cuál es el efecto principal de \\(A\\)?

- A) 10
- B) 20
- **C) 15** *(opción correcta)*
- D) 5

**Solución.**

\\[
\text{Efecto}(A) = \frac{30 + 45}{2} - \frac{20 + 25}{2} = 37.5 - 22.5 = 15.
\\]

**Análisis de distractores.**
- *A)* Es el efecto de \\(A\\) solo con \\(B\\) bajo.
- *B)* Es el efecto de \\(A\\) solo con \\(B\\) alto.
- *D)* Es el efecto de la interacción: \\(\tfrac12[(45 - 25) - (30 - 20)] = 5\\).

*Sección 4.1 (Definición 4.2).*

---

### C.17 Reactivo DE-U4-04: Correlación intraclase

**Enunciado.** En un modelo de un factor aleatorio se estimó \\(\hat{\sigma}\_\tau^2 = 3\\) y \\(\hat{\sigma}^2 = 1\\). ¿Cuál es la correlación intraclase?

- A) 3
- B) 0.25
- C) 0.33
- **D) 0.75** *(opción correcta)*

**Solución.** \\(\rho = \sigma\_\tau^2/(\sigma\_\tau^2 + \sigma^2) = 3/4 = 0.75\\): tres cuartas partes de la variabilidad total se deben al factor aleatorio.

**Análisis de distractores.**
- *A)* Es el cociente \\(\sigma\_\tau^2/\sigma^2\\), que no es una proporción.
- *B)* Es la proporción debida al error, \\(\sigma^2/(\sigma\_\tau^2 + \sigma^2)\\).
- *C)* Es \\(\sigma^2/\sigma\_\tau^2\\).

*Sección 4.7 (Definición 4.6).*

---

### C.18 Reactivo DE-U4-05: Elección de la transformación

**Enunciado.** El perfil de Box–Cox de un experimento con conteos da \\(\hat{\lambda} = 0.5\\) con un intervalo del 95 % de \\([0.30,\ 0.75]\\). ¿Qué transformación conviene?

- **A) La raíz cuadrada.** *(opción correcta)*
- B) El logaritmo.
- C) Ninguna, los datos originales son adecuados.
- D) El recíproco.

**Solución.** El intervalo excluye \\(\lambda = 1\\), de modo que los datos originales no son adecuados, y excluye \\(\lambda = 0\\) y \\(\lambda = -1\\). El valor \\(\lambda = 0.5\\), la raíz cuadrada, está en el intervalo y es además la transformación teórica para conteos de Poisson.

**Análisis de distractores.**
- *B)* Corresponde a \\(\lambda = 0\\), que queda fuera del intervalo.
- *C)* Corresponde a \\(\lambda = 1\\), también fuera del intervalo.
- *D)* Corresponde a \\(\lambda = -1\\).

*Sección 4.5.*

---

### C.19 Reactivo DE-U4-06: Prueba en el modelo aleatorio

**Enunciado.** En un factorial de dos factores, ambos aleatorios, ¿contra qué cuadrado medio se prueba la hipótesis \\(H\_0: \sigma\_\tau^2 = 0\\) del factor \\(A\\)?

- A) \\(CM\_E\\)
- B) \\(CM\_B\\)
- **C) \\(CM\_{AB}\\)** *(opción correcta)*
- D) \\(CM\_A + CM\_{AB}\\)

**Solución.** \\(\mathbb{E}[CM\_A] = \sigma^2 + n\sigma\_{\tau\beta}^2 + bn\sigma\_\tau^2\\). Bajo \\(H\_0\\) se reduce a \\(\sigma^2 + n\sigma\_{\tau\beta}^2 = \mathbb{E}[CM\_{AB}]\\), así que el denominador correcto es \\(CM\_{AB}\\).

**Análisis de distractores.**
- *A)* Sería correcto en el modelo de efectos fijos. En el aleatorio, si \\(\sigma\_{\tau\beta}^2 > 0\\), el cociente \\(CM\_A/CM\_E\\) tiende a ser grande aunque \\(\sigma\_\tau^2 = 0\\).
- *B)* \\(CM\_B\\) incluye \\(\sigma\_\beta^2\\), que no aparece en \\(\mathbb{E}[CM\_A]\\).
- *D)* No es un cuadrado medio con la esperanza requerida.

*Sección 4.7.5.*

---

## Unidad 5. Factoriales \\(2^k\\) y fraccionados

### C.20 Reactivo DE-U5-01: Efecto a partir del contraste

**Enunciado.** En un factorial \\(2^4\\) sin réplicas, el contraste de un efecto vale 40. ¿Cuál es la estimación del efecto?

- A) 2.5
- **B) 5** *(opción correcta)*
- C) 10
- D) 100

**Solución.** Con \\(n = 1\\) y \\(k = 4\\), \\(\text{Efecto} = \text{Contraste}/(n2^{k-1}) = 40/8 = 5\\).

**Análisis de distractores.**
- *A)* Divide entre \\(2^k = 16\\); ese divisor da el coeficiente de regresión, que es la mitad del efecto.
- *C)* Divide entre \\(2^{k-2} = 4\\).
- *D)* Es la suma de cuadrados, \\(40^2/16\\).

*Sección 5.1 (Teorema 5.1).*

---

### C.21 Reactivo DE-U5-02: Alias en una fracción un medio

**Enunciado.** En la fracción \\(2^{4-1}\\) con relación definidora \\(I = ABCD\\), ¿cuál es el alias de la interacción \\(AC\\)?

- A) \\(ABCD\\)
- B) \\(B\\)
- C) \\(AD\\)
- **D) \\(BD\\)** *(opción correcta)*

**Solución.** \\(AC \cdot ABCD = A^2BC^2D = BD\\), porque cada letra repetida se elimina.

**Análisis de distractores.**
- *A)* Es la palabra de la relación definidora, que es alias de la media.
- *B)* Elimina letras de más.
- *C)* Es otra interacción doble, que forma cadena con \\(BC\\).

*Sección 5.2 (Proposición 5.2).*

---

### C.22 Reactivo DE-U5-03: Resolución

**Enunciado.** Un diseño fraccionado de resolución IV garantiza que:

- A) Ningún efecto está confundido con otro.
- B) Las interacciones dobles no se confunden entre sí.
- **C) Los efectos principales no se confunden con otros efectos principales ni con interacciones dobles.** *(opción correcta)*
- D) Los efectos principales pueden confundirse con interacciones dobles.

**Solución.** Con resolución \\(R = 4\\), la Proposición 5.3 dice que un efecto principal (\\(s = 1\\)) solo puede ser alias de efectos de al menos \\(4 - 1 = 3\\) letras. Las interacciones dobles (\\(s = 2\\)) pueden ser alias de otras interacciones dobles.

**Análisis de distractores.**
- *A)* Solo el factorial completo no tiene confusiones.
- *B)* Esa garantía corresponde a la resolución V.
- *D)* Describe la resolución III.

*Sección 5.2.3.*

---

### C.23 Reactivo DE-U5-04: Tamaño de una fracción

**Enunciado.** ¿Cuántas corridas requiere un diseño \\(2^{7-3}\\)?

- A) 128
- B) 32
- **C) 16** *(opción correcta)*
- D) 8

**Solución.** \\(2^{7-3} = 2^4 = 16\\), la octava parte de las 128 corridas del factorial completo.

**Análisis de distractores.**
- *A)* Es el factorial completo, \\(2^7\\).
- *B)* Corresponde a una fracción un cuarto, \\(2^{7-2}\\).
- *D)* Corresponde a \\(2^{7-4}\\).

*Sección 5.2.3.*
