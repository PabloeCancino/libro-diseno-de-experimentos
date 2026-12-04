# Auto-examen semestral

Este auto-examen es un **simulacro del examen final** de Diseño de Experimentos (CBIMAT-264). Cubre las cuatro unidades del programa y la unidad complementaria, con la estructura de un examen final: reactivos de opción múltiple, problemas de cálculo y demostraciones.

Su propósito es mostrarte con precisión qué temas dominas y cuáles debes repasar antes del examen verdadero. Por eso cada reactivo está vinculado a la sección del libro donde se estudia su contenido.

---

## Instrucciones de aplicación

1. **Momento recomendado:** resuélvelo dos o tres semanas antes del examen final, para tener tiempo de repasar los temas débiles.
2. **Condiciones de examen real:** reserva **3 horas continuas**, sin apuntes, sin el libro y sin consultar las soluciones. Puedes usar una calculadora científica no programable y la tabla de cuantiles que aparece abajo.
3. **Distribución del tiempo sugerida:**

| Parte | Contenido | Reactivos | Puntos | Tiempo sugerido |
|---|---|---|---|---|
| I | Opción múltiple | 1 a 20 | 20 | 30 min |
| II | Problemas de cálculo | 21 a 26 | 36 | 80 min |
| III | Demostraciones | 27 a 30 | 44 | 70 min |
| | **Total** | **30** | **100** | **3 h** |

4. **Al terminar:** califícate con la clave y las rúbricas del final de esta página. En un problema, un resultado correcto sin planteamiento no recibe el puntaje completo; en una demostración, una idea correcta mal justificada tampoco. Después llena la tabla de diagnóstico para decidir qué repasar.

### Tabla de cuantiles

| Cuantil | Valor | | Cuantil | Valor |
|---|---|---|---|---|
| \\(F\_{0.05,\\,1,\\,4}\\) | 7.71 | | \\(F\_{0.05,\\,2,\\,12}\\) | 3.89 |
| \\(F\_{0.05,\\,2,\\,6}\\) | 5.14 | | \\(F\_{0.05,\\,4,\\,15}\\) | 3.06 |
| \\(F\_{0.05,\\,3,\\,6}\\) | 4.76 | | \\(q\_{0.05}(3, 12)\\) | 3.77 |

---

## Parte I. Opción múltiple (20 puntos, 1 punto cada reactivo)

Elige **una sola** respuesta en cada reactivo.

### Unidad 1. Introducción al diseño de experimentos

**1.** ¿Cuál de los siguientes **no** es uno de los principios básicos del diseño de experimentos?

- A) Aleatorización
- B) Replicación
- C) Normalización de la respuesta
- D) Bloqueo

**2.** Un experimentador sabe que la humedad ambiental cambia de un día a otro y afecta la respuesta, pero no le interesa estudiarla. Lo más adecuado es:

- A) Ignorarla, porque la aleatorización elimina su efecto.
- B) Usar el día como factor de bloque.
- C) Hacer todas las corridas de un tratamiento el mismo día.
- D) Incluir la humedad como un factor de tratamiento con varios niveles.

**3.** Se prepara una sola charola con el método solar y su humedad se mide tres veces con el mismo instrumento. Estas tres mediciones son:

- A) Tres réplicas del tratamiento.
- B) Tres unidades experimentales.
- C) Mediciones repetidas de una misma unidad experimental.
- D) Tres bloques.

**4.** El orden correcto de las etapas de un experimento es:

- A) Análisis, planeación, ejecución, conclusiones.
- B) Planeación, ejecución, análisis, interpretación y conclusiones.
- C) Ejecución, planeación, análisis, conclusiones.
- D) Planeación, análisis, ejecución, conclusiones.

### Unidad 2. Experimentos con un solo factor

**5.** En el modelo de efectos fijos de un DCA balanceado, \\(\mathbb{E}[CM\_{Trat}]\\) es igual a:

- A) \\(\sigma^2\\)
- B) \\(\sigma^2 + n\sum\_i\tau\_i^2\\)
- C) \\(\sigma^2 + \dfrac{n\sum\_i\tau\_i^2}{k - 1}\\)
- D) \\(\dfrac{n\sum\_i\tau\_i^2}{k - 1}\\)

**6.** En un ANOVA de un factor con \\(\alpha = 0.05\\) se obtiene un valor \\(p = 0.03\\). La conclusión correcta es:

- A) Todas las medias de los tratamientos son distintas entre sí.
- B) Al menos una media difiere de las demás.
- C) La probabilidad de que \\(H\_0\\) sea cierta es 0.03.
- D) No hay diferencias entre tratamientos.

**7.** La prueba de Dunnett se usa cuando se quiere:

- A) Comparar todos los pares de tratamientos.
- B) Comparar cada tratamiento con un control.
- C) Verificar la normalidad de los residuos.
- D) Ordenar los tratamientos de menor a mayor.

**8.** La prueba de Kruskal–Wallis es una alternativa al ANOVA de un factor cuando:

- A) Hay más de dos tratamientos.
- B) El diseño está desbalanceado.
- C) El supuesto de normalidad no es razonable.
- D) Se quiere estimar componentes de varianza.

### Unidad 3. Diseños de bloques

**9.** Además de normalidad, varianza constante e independencia, el modelo del DBCA supone:

- A) Que los bloques no tienen efecto.
- B) Que no hay interacción entre tratamientos y bloques.
- C) Que el número de bloques es igual al de tratamientos.
- D) Que los bloques se asignan al azar a los tratamientos.

**10.** Si se bloquea por un factor que en realidad no influye en la respuesta, la principal consecuencia es:

- A) Se invalida el experimento.
- B) Se pierden grados de libertad del error sin reducir su varianza.
- C) Aumenta la tasa de error tipo I.
- D) Las medias de los tratamientos quedan sesgadas.

**11.** Un cuadro latino de orden 6 requiere:

- A) 6 corridas
- B) 12 corridas
- C) 36 corridas
- D) 216 corridas

**12.** Un cuadro grecolatino de orden \\(p\\) se forma:

- A) Superponiendo dos cuadrados latinos ortogonales de orden \\(p\\).
- B) Repitiendo dos veces el mismo cuadrado latino.
- C) Agregando una réplica a un cuadro latino.
- D) Intercambiando renglones y columnas de un cuadro latino.

### Unidad 4. Diseños factoriales

**13.** Un factorial \\(2 \times 3 \times 4\\) con dos réplicas requiere:

- A) 9 corridas
- B) 24 corridas
- C) 48 corridas
- D) 96 corridas

**14.** En el factorial del reactivo anterior, ¿cuántos grados de libertad tiene la interacción triple?

- A) 6
- B) 24
- C) 3
- D) 23

**15.** En un factorial de dos factores la interacción resultó significativa. La forma correcta de comparar los niveles de \\(A\\) es:

- A) Con las medias marginales de \\(A\\), promediando sobre \\(B\\).
- B) Dentro de cada nivel de \\(B\\), mediante efectos simples.
- C) Eliminando la interacción del modelo y repitiendo el análisis.
- D) No se pueden comparar.

**16.** Si la desviación estándar de la respuesta es proporcional a su media, la transformación que estabiliza la varianza es:

- A) \\(\sqrt{y}\\)
- B) \\(\ln y\\)
- C) \\(1/y\\)
- D) \\(y^2\\)

**17.** Un factor es aleatorio cuando:

- A) Sus niveles se asignan al azar a las unidades experimentales.
- B) Sus niveles son una muestra aleatoria de una población de niveles y el interés está en esa población.
- C) Su efecto no es significativo.
- D) Tiene muchos niveles.

### Unidad 5. Factoriales \\(2^k\\) y fraccionados

**18.** En un factorial \\(2^5\\) sin réplicas, ¿cuántos efectos se pueden estimar?

- A) 5
- B) 15
- C) 31
- D) 32

**19.** La fracción \\(2^{5-1}\\) con \\(I = ABCDE\\) tiene resolución:

- A) III
- B) IV
- C) V
- D) VI

**20.** Después de correr una fracción un medio, se corre la fracción complementaria con el propósito de:

- A) Estimar el error puro.
- B) Separar los efectos que estaban confundidos como alias.
- C) Probar la curvatura.
- D) Reducir el número total de corridas.

---

## Parte II. Problemas de cálculo (36 puntos, 6 puntos cada reactivo)

**21.** Se comparan tres variedades de chile con cinco parcelas por variedad en un DCA. Las medias de rendimiento (kg por parcela) fueron 12, 15 y 18, y las varianzas muestrales dentro de cada variedad 4, 5 y 3. (a) Construye la tabla de ANOVA y decide con \\(\alpha = 0.05\\). (b) Compara las variedades con el HSD de Tukey.

**22.** Se planea un DCA con \\(k = 3\\) tratamientos. Un estudio previo indica \\(\sigma^2 \approx 4\\), y se quiere detectar con potencia de al menos 0.80 una diferencia de \\(D = 3\\) unidades entre dos medias, con \\(\alpha = 0.05\\). (a) Calcula el valor mínimo de \\(\sum\_i\tau\_i^2\\) compatible con esa diferencia y escribe \\(\lambda\\) en función de \\(n\\). (b) Con la tabla siguiente, que da la potencia de la prueba F para cada \\(n\\), elige el número de réplicas.

| \\(n\\) | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|
| Potencia | 0.546 | 0.631 | 0.705 | 0.766 | 0.817 | 0.858 |

**23.** Tres tratamientos se aplicaron en cuatro bloques:

| Tratamiento | Bloque 1 | Bloque 2 | Bloque 3 | Bloque 4 |
|---|---|---|---|---|
| T1 | 10 | 12 | 14 | 12 |
| T2 | 13 | 15 | 16 | 16 |
| T3 | 9 | 12 | 12 | 11 |

(a) Construye la tabla de ANOVA del DBCA y decide sobre los tratamientos. (b) Indica cuál habría sido \\(SC\_E\\) si los datos se hubieran analizado como DCA y comenta la diferencia.

**24.** Un factorial \\(2^2\\) con dos réplicas dio los resultados siguientes:

| | \\(B^-\\) | \\(B^+\\) |
|---|---|---|
| \\(A^-\\) | 18, 20 | 21, 23 |
| \\(A^+\\) | 26, 28 | 37, 35 |

(a) Estima los efectos \\(A\\), \\(B\\) y \\(AB\\). (b) Construye la tabla de ANOVA y decide con \\(\alpha = 0.05\\). (c) Interpreta la interacción.

**25.** En un estudio con cinco lotes elegidos al azar y cuatro mediciones por lote se obtuvo \\(CM\_{Lotes} = 10.4\\) y \\(CM\_E = 2.0\\). (a) Prueba \\(H\_0: \sigma\_\tau^2 = 0\\). (b) Estima \\(\sigma\_\tau^2\\), \\(\sigma^2\\) y la correlación intraclase.

**26.** Se construye una fracción \\(2^{5-2}\\) con los generadores \\(D = AB\\) y \\(E = AC\\). (a) Escribe la relación definidora completa. (b) Indica la resolución del diseño. (c) Escribe los alias de \\(A\\) y de \\(D\\).

---

## Parte III. Demostraciones (44 puntos, 11 puntos cada una)

**27.** Demuestra que en el diseño completamente al azar \\(SC\_T = SC\_{Trat} + SC\_E\\).

**28.** En el modelo de efectos fijos del DCA balanceado, demuestra que \\(\mathbb{E}[CM\_E] = \sigma^2\\) y que \\(\mathbb{E}[CM\_{Trat}] = \sigma^2 + n\sum\_i\tau\_i^2/(k - 1)\\).

**29.** En el modelo de un factor aleatorio \\(Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}\\) con \\(\tau\_i \sim \mathcal{N}(0, \sigma\_\tau^2)\\), demuestra que \\(\mathbb{E}[CM\_{Trat}] = \sigma^2 + n\sigma\_\tau^2\\) y deduce un estimador insesgado de \\(\sigma\_\tau^2\\).

**30.** En un factorial \\(2^k\\) con \\(n\\) réplicas, demuestra que la varianza de la estimación de cualquier efecto es \\(\sigma^2/(n2^{k-2})\\). Después demuestra que, en una fracción con relación definidora \\(I = W\\), el contraste de un efecto \\(X\\) estima la suma \\(X + XW\\).

---

## Clave de respuestas y soluciones

No abras estos bloques hasta haber terminado el examen completo.

<details>
<summary><strong>Mostrar u ocultar la clave de la Parte I</strong></summary>

| Reactivo | Respuesta | Justificación breve |
|---|---|---|
| 1 | C | Los principios son aleatorización, replicación y bloqueo. La normalidad es un supuesto del análisis, no un principio de diseño. |
| 2 | B | El día es una fuente de variación conocida que no interesa estudiar: se bloquea. A deja su efecto en el error; C lo confunde con los tratamientos. |
| 3 | C | Las tres mediciones comparten la misma charola; solo hay una unidad experimental. Tratarlas como réplicas es pseudorreplicación. |
| 4 | B | Planeación, ejecución, análisis e interpretación. |
| 5 | C | Teorema 2.2. B olvida dividir entre los grados de libertad y D olvida el término de error. |
| 6 | B | Rechazar \\(H\_0\\) dice que no todas las medias son iguales. A exige más de lo que la prueba dice; C interpreta mal el valor \\(p\\). |
| 7 | B | Dunnett controla la tasa de error de las \\(k - 1\\) comparaciones contra el control. |
| 8 | C | Kruskal–Wallis compara rangos y no requiere normalidad. |
| 9 | B | El modelo es aditivo: el efecto de cada tratamiento es el mismo en todos los bloques. |
| 10 | B | Cada bloque consume grados de libertad del error; si los bloques no difieren, la varianza del error no baja y la prueba pierde potencia. |
| 11 | C | \\(p^2 = 36\\). |
| 12 | A | Definición 3.7. |
| 13 | C | \\(2 \times 3 \times 4 \times 2 = 48\\). A suma los niveles y B olvida las réplicas. |
| 14 | A | \\((2-1)(3-1)(4-1) = 6\\). |
| 15 | B | Con interacción, las medias marginales promedian efectos que cambian con \\(B\\). |
| 16 | B | \\(\sigma \propto \mu\\) corresponde a \\(\alpha = 1\\) en el Corolario 2.1. A corresponde a conteos (\\(\alpha = 1/2\\)). |
| 17 | B | Lo que define un factor aleatorio es cómo se eligieron sus niveles y a qué población se refiere la inferencia. A describe la aleatorización, que se aplica a todo experimento. |
| 18 | C | \\(2^5 - 1 = 31\\). |
| 19 | C | La única palabra tiene cinco letras. |
| 20 | B | Las dos fracciones juntas forman el factorial completo y separan cada cadena de alias. |

</details>

<details>
<summary><strong>Mostrar u ocultar las soluciones de la Parte II</strong></summary>

**Reactivo 21.** La gran media es 15. \\(SC\_{Trat} = 5[(12 - 15)^2 + 0^2 + (18 - 15)^2] = 90\\) con 2 gl, de modo que \\(CM\_{Trat} = 45\\). \\(SC\_E = 4(4 + 5 + 3) = 48\\) con 12 gl, y \\(CM\_E = 4\\). Entonces \\(F\_0 = 45/4 = 11.25 > 3.89\\): se rechaza la igualdad de medias. El HSD es \\(3.77\sqrt{4/5} = 3.37\\). Las diferencias son 3, 3 y 6: solo la primera variedad difiere de la tercera. Las variedades 1 y 2, y 2 y 3, no se distinguen con estos datos.

*Rúbrica:* tabla de ANOVA correcta (3 puntos), decisión (1), HSD y comparaciones (2).

**Reactivo 22.** (a) Por la Proposición 2.7, \\(\sum\tau\_i^2 \ge D^2/2 = 4.5\\), y \\(\lambda = n(4.5)/4 = 1.125\\,n\\). (b) La potencia supera 0.80 por primera vez con \\(n = 10\\) (0.817), de modo que se necesitan 10 réplicas por tratamiento y 30 corridas.

*Rúbrica:* valor mínimo de \\(\sum\tau\_i^2\\) con justificación (2 puntos), expresión de \\(\lambda\\) (2), elección de \\(n\\) (2).

**Reactivo 23.** Totales: tratamientos 48, 60, 44; bloques 32, 39, 42, 39; gran total 152; \\(\sum Y^2 = 1980\\). Con \\(C = 152^2/12 = 1925.33\\):

| Fuente | SC | gl | CM | \\(F\_0\\) |
|---|---|---|---|---|
| Tratamientos | 34.67 | 2 | 17.33 | 52.0 |
| Bloques | 18.00 | 3 | 6.00 | |
| Error | 2.00 | 6 | 0.333 | |
| Total | 54.67 | 11 | | |

Como \\(52.0 > 5.14\\), los tratamientos difieren. (b) Como DCA, \\(SC\_E = 18 + 2 = 20\\) con 9 gl, \\(CM\_E = 2.22\\), casi siete veces mayor: la variación entre bloques habría inflado el error.

*Rúbrica:* sumas de cuadrados (3 puntos), tabla y decisión (1), comparación con el DCA (2).

**Reactivo 24.** Totales: \\((1) = 38\\), \\(a = 54\\), \\(b = 44\\), \\(ab = 72\\). Contrastes: \\(A = -38 + 54 - 44 + 72 = 44\\), \\(B = -38 - 54 + 44 + 72 = 24\\), \\(AB = 38 - 54 - 44 + 72 = 12\\). Con \\(n = 2\\): efectos \\(A = 44/4 = 11\\), \\(B = 6\\), \\(AB = 3\\); sumas de cuadrados \\(44^2/8 = 242\\), \\(72\\) y \\(18\\). \\(SC\_E = 8\\) con 4 gl, \\(CM\_E = 2\\). Los cocientes \\(F\\) son 121, 36 y 9, todos mayores que 7.71. (c) El efecto de \\(A\\) es de 8 con \\(B\\) bajo y de 14 con \\(B\\) alto: subir \\(A\\) rinde más cuando \\(B\\) está alto.

*Rúbrica:* efectos (2 puntos), ANOVA y decisión (2), interpretación (2).

**Reactivo 25.** (a) \\(F\_0 = 10.4/2.0 = 5.2 > F\_{0.05,\\,4,\\,15} = 3.06\\): se rechaza \\(H\_0\\). (b) \\(\hat{\sigma}^2 = 2.0\\), \\(\hat{\sigma}\_\tau^2 = (10.4 - 2.0)/4 = 2.1\\) y \\(\hat{\rho} = 2.1/4.1 = 0.512\\).

*Rúbrica:* prueba (2 puntos), componentes (3), correlación intraclase (1).

**Reactivo 26.** (a) \\(I = ABD = ACE = BCDE\\), donde \\(BCDE = ABD \cdot ACE\\). (b) Resolución III. (c) \\(A = BD = CE = ABCDE\\) y \\(D = AB = ACDE = BCE\\).

*Rúbrica:* relación definidora (2 puntos), resolución (1), alias (3).

</details>

<details>
<summary><strong>Mostrar u ocultar las soluciones de la Parte III</strong></summary>

**Reactivo 27.** Es el Teorema 2.1. Se escribe \\(Y\_{ij} - \bar{Y}\_{\cdot\cdot} = (\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}) + (Y\_{ij} - \bar{Y}\_{i\cdot})\\), se eleva al cuadrado y se suma. El producto cruzado vale \\(2\sum\_i(\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})\sum\_j(Y\_{ij} - \bar{Y}\_{i\cdot}) = 0\\), porque la suma interior es cero para cada \\(i\\).

**Reactivo 28.** Es el Teorema 2.2. Para el error, dentro de cada tratamiento \\(\mathbb{E}\left[\sum\_j (Y\_{ij} - \bar{Y}\_{i\cdot})^2\right] = (n - 1)\sigma^2\\), y al sumar sobre \\(i\\) y dividir entre \\(k(n - 1)\\) se obtiene \\(\sigma^2\\). Para los tratamientos, \\(\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot} = \tau\_i + (\bar{\varepsilon}\_{i\cdot} - \bar{\varepsilon}\_{\cdot\cdot})\\); la esperanza del cuadrado es \\(\tau\_i^2 + \sigma^2(k - 1)/(kn)\\), el producto cruzado tiene esperanza cero y al multiplicar por \\(n\\), sumar sobre \\(i\\) y dividir entre \\(k - 1\\) resulta \\(\sigma^2 + n\sum\tau\_i^2/(k - 1)\\).

**Reactivo 29.** Es el Teorema 2.11. Las medias \\(\bar{Y}\_{i\cdot}\\) son independientes con varianza \\(\sigma\_\tau^2 + \sigma^2/n\\), de modo que \\(\mathbb{E}\left[\sum\_i(\bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot})^2\right] = (a - 1)(\sigma\_\tau^2 + \sigma^2/n)\\). Al multiplicar por \\(n\\) y dividir entre \\(a - 1\\) se obtiene \\(\sigma^2 + n\sigma\_\tau^2\\). Como \\(\mathbb{E}[CM\_E] = \sigma^2\\), el estimador \\((CM\_{Trat} - CM\_E)/n\\) es insesgado para \\(\sigma\_\tau^2\\).

**Reactivo 30.** Es el Teorema 5.1 y la Proposición 5.2. El efecto es la diferencia de dos medias independientes de \\(n2^{k-1}\\) observaciones cada una, con varianza \\(2\sigma^2/(n2^{k-1}) = \sigma^2/(n2^{k-2})\\). En la fracción, la columna de \\(W\\) es la columna de unos, y la de \\(XW\\) es la de \\(X\\) multiplicada por ella; las dos columnas coinciden, así que el contraste tiene esperanza igual a la suma de los dos efectos.

### Rúbrica general (11 puntos por demostración)

| Criterio | Puntos |
|---|---|
| Planteamiento correcto: se escribe el modelo y lo que se quiere demostrar | 2 |
| Desarrollo algebraico completo y sin saltos injustificados | 5 |
| Uso explícito de los supuestos (independencia, restricciones, normalidad cuando se requiere) | 2 |
| Conclusión clara y, cuando se pide, la consecuencia (estimador, prueba) | 2 |

</details>

---

## Diagnóstico y plan de repaso

### Tabla de diagnóstico

| Unidad | Reactivos | Puntos posibles | Tus puntos | Porcentaje |
|---|---|---|---|---|
| 1. Introducción | 1 a 4 | 4 | | |
| 2. Un factor | 5 a 8, 21, 22, 27, 28 | 38 | | |
| 3. Bloques | 9 a 12, 23 | 10 | | |
| 4. Factoriales | 13 a 17, 24, 25, 29 | 28 | | |
| 5. \\(2^k\\) y fraccionados | 18 a 20, 26, 30 | 20 | | |
| **Total** | | **100** | | |

### Interpretación del resultado

| Puntaje total | Diagnóstico | Qué hacer |
|---|---|---|
| 85 a 100 | Preparación sólida | Repasa los reactivos fallados y practica las demostraciones con límite de tiempo. |
| 70 a 84 | Preparación aceptable con huecos | Repasa las unidades con menos del 70 % y rehaz los reactivos sin ver las soluciones. |
| 50 a 69 | Preparación insuficiente | Estudia de nuevo las secciones señaladas abajo y resuelve los ejercicios de cada unidad antes de repetir el auto-examen. |
| Menos de 50 | Se requiere un plan de estudio completo | Empieza por la Unidad 2, que es la base de las demás, y busca asesoría con tu profesor. |

Más allá del total, cualquier unidad por debajo del 60 % merece atención prioritaria.

### Mapa de repaso

| Si fallaste el reactivo… | Repasa la sección |
|---|---|
| 3 | [1.2 Definiciones básicas](../unidad1/02-definiciones-basicas.md) |
| 4 | [1.3 Etapas del diseño de un experimento](../unidad1/03-etapas-diseno.md) |
| 1, 2 | [1.5 Principios básicos](../unidad1/05-principios-basicos.md) |
| 5, 6, 21, 27, 28 | [2.1 DCA y análisis de varianza](../unidad2/01-dca-anova.md) y [2.5 El ANOVA como modelo lineal](../unidad2/05-modelo-lineal.md) |
| 7, 21 (b) | [2.2 Comparaciones múltiples](../unidad2/02-comparaciones-multiples.md) |
| 8 | [2.3 Verificación de supuestos](../unidad2/03-verificacion-supuestos.md) |
| 22 | [2.4 Tamaño de muestra y potencia](../unidad2/04-tamano-muestra.md) |
| 9, 10, 23 | [3.1 Bloques completos al azar](../unidad3/01-bloques-completos-azar.md) |
| 11 | [3.2 Cuadro latino](../unidad3/02-cuadro-latino.md) |
| 12 | [3.3 Cuadro grecolatino](../unidad3/03-cuadro-grecolatino.md) |
| 13, 14, 24 | [4.3 Dos factores](../unidad4/03-dos-factores.md) y [4.4 Tres factores](../unidad4/04-tres-factores.md) |
| 15 | [4.3.5 Efectos simples](../unidad4/03-dos-factores.md) |
| 16 | [2.3.6 Transformaciones](../unidad2/03-verificacion-supuestos.md) |
| 17, 25, 29 | [2.6 Efectos aleatorios](../unidad2/06-efectos-aleatorios.md) |
| 18, 30 | [5.1 Factoriales 2ᵏ](../unidad5/01-factorial-2k.md) |
| 19, 20, 26, 30 | [5.2 Fraccionados](../unidad5/02-factorial-fraccionado.md) |

Para practicar más reactivos de opción múltiple, consulta el [Apéndice C. Banco de reactivos resueltos](../apendices/c-banco-reactivos.md).
