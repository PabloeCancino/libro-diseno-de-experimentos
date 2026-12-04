# Ejercicios y proyectos de la Unidad 2

## Bloque A: Diseño completamente al azar y ANOVA

1. Demuestre las fórmulas de cálculo \\(SC\_T = \sum\_i\sum\_j Y\_{ij}^2 - Y\_{\cdot\cdot}^2/N\\) y \\(SC\_{Trat} = \sum\_i Y\_{i\cdot}^2/n\_i - Y\_{\cdot\cdot}^2/N\\) a partir de las definiciones de la Sección 2.1.3.
2. Muestre que, en el modelo de la Definición 2.2, los estimadores \\(\hat{\mu} = \bar{Y}\_{\cdot\cdot}\\) y \\(\hat{\tau}\_i = \bar{Y}\_{i\cdot} - \bar{Y}\_{\cdot\cdot}\\) minimizan \\(\sum\_i\sum\_j (Y\_{ij} - \mu - \tau\_i)^2\\) sujeto a \\(\sum\_i n\_i\tau\_i = 0\\).
3. Pruebe que con \\(k = 2\\) tratamientos el estadístico \\(F\_0\\) del ANOVA es igual al cuadrado del estadístico \\(t\\) de la prueba de dos muestras con varianza combinada. ¿Qué relación hay entre los valores críticos \\(F\_{\alpha,1,\nu}\\) y \\(t\_{\alpha/2,\nu}\\)?
4. Una empresa constructora compara cuatro aditivos (A, B, C, D) en la resistencia a la compresión (MPa) de cilindros de concreto a los 28 días. Cada aditivo se aplicó a cinco cilindros asignados al azar. Los datos están en `datos/u2_ej_concreto.csv`:

   | Aditivo | Resistencia (MPa) |
   |---|---|
   | A | 28.4, 27.1, 29.0, 28.2, 27.6 |
   | B | 30.2, 31.5, 29.8, 30.9, 31.1 |
   | C | 27.9, 28.8, 27.2, 28.5, 28.1 |
   | D | 32.4, 31.2, 33.0, 32.1, 32.6 |

   (a) Escriba el modelo y las hipótesis. (b) Construya a mano la tabla de ANOVA y concluya con \\(\alpha = 0.05\\). (c) Estime \\(\sigma^2\\) y los efectos \\(\tau\_i\\). (d) Calcule \\(R^2\\) e interprételo.
5. Complete la siguiente tabla de ANOVA de un DCA balanceado y obtenga el número de tratamientos y de réplicas:

   | Fuente | SC | gl | CM | \\(F\_0\\) |
   |---|---|---|---|---|
   | Tratamientos | | 4 | 18.5 | |
   | Error | 45.0 | | | |
   | Total | | 29 | | |

## Bloque B: Comparaciones múltiples

6. Con los datos del Ejercicio 4, aplique las pruebas LSD, de Tukey y de Duncan. Resuma los resultados con letras. ¿Coinciden los tres métodos?
7. Suponga que el aditivo A es el que la empresa usa actualmente. Aplique la prueba de Dunnett para decidir qué aditivos aumentan la resistencia respecto de A.
8. Use la desigualdad de Boole para demostrar que el procedimiento de Bonferroni, que hace cada una de \\(m\\) comparaciones al nivel \\(\alpha/m\\), tiene tasa de error por familia a lo más \\(\alpha\\).
9. Explique por qué la prueba LSD sin protección puede declarar diferencias inexistentes con alta probabilidad cuando \\(k\\) es grande. Estime por simulación, con \\(k = 6\\), \\(n = 5\\) y \\(H\_0\\) verdadera, la proporción de experimentos en los que el LSD declara al menos una diferencia.

## Bloque C: Supuestos y tamaño de muestra

10. Para los datos del Ejercicio 4, obtenga los residuos, construya la gráfica Q-Q y la de residuos contra valores ajustados, y aplique las pruebas de Shapiro-Wilk y de Levene. ¿Es adecuado el modelo?
11. En un vivero se comparan tres sustratos en el número de días a la germinación de semillas de chile. Por pérdidas durante el experimento, el diseño quedó desbalanceado (`datos/u2_ej_germinacion.csv`):

    | Sustrato | Días a la germinación |
    |---|---|
    | Turba | 6.1, 5.8, 6.4, 6.0 |
    | Fibra de coco | 7.2, 6.9, 7.5, 7.0, 7.4 |
    | Composta | 6.8, 7.1, 6.5 |

    Construya la tabla de ANOVA con las fórmulas para \\(n\_i\\) distintos y compare los sustratos con la prueba de Tukey-Kramer, que usa \\(\sqrt{\frac{CM\_E}{2}\left(\frac{1}{n\_i} + \frac{1}{n\_l}\right)}\\) en lugar de \\(\sqrt{CM\_E/n}\\).
12. Se planea un experimento con cinco tratamientos. Por estudios previos, \\(\sigma \approx 2.5\\). ¿Cuántas réplicas por tratamiento se necesitan para detectar, con potencia 0.90 y \\(\alpha = 0.05\\), una diferencia de 4 unidades entre dos medias?
13. Demuestre que el parámetro de no centralidad del Teorema 2.6 se puede escribir como \\(\lambda = \frac{n}{\sigma^2}\sum\_{i}(\mu\_i - \bar{\mu})^2\\), con \\(\bar{\mu} = \frac{1}{k}\sum\_i \mu\_i\\).

## Bloque D: Reactivos de opción múltiple

14. En un DCA con 5 tratamientos y 4 réplicas cada uno, los grados de libertad del error son:
    - A) 19
    - B) 16
    - C) 15
    - D) 4
15. Si \\(H\_0\\) es verdadera, el valor esperado de \\(CM\_{Trat}\\) es:
    - A) 0
    - B) \\(\sigma^2\\)
    - C) \\(\sigma^2 + n\sum\tau\_i^2/(k-1)\\)
    - D) 1
16. ¿Cuál prueba controla exactamente la tasa de error por familia al comparar todos los pares de medias en un diseño balanceado?
    - A) LSD de Fisher
    - B) Duncan
    - C) Tukey
    - D) Shapiro-Wilk
17. En la gráfica de residuos contra valores ajustados se observa que la dispersión aumenta con la media. Esto indica principalmente:
    - A) Falta de independencia.
    - B) Varianza no constante.
    - C) Que el efecto de los tratamientos es nulo.
    - D) Un error de cálculo en \\(SC\_E\\).
18. Al aumentar el número de réplicas \\(n\\), manteniendo fijos \\(\alpha\\), \\(\sigma^2\\) y los efectos \\(\tau\_i\\), la potencia de la prueba \\(F\\):
    - A) Disminuye.
    - B) No cambia.
    - C) Aumenta.
    - D) Puede aumentar o disminuir según \\(k\\).

*Respuestas del Bloque D:* 14 C, 15 B, 16 C, 17 B, 18 C.

*Respuestas numéricas seleccionadas.* Ejercicio 4: \\(SC\_{Trat} = 63.888\\), \\(SC\_E = 7.384\\), \\(F\_0 = 46.15\\). Ejercicio 11: \\(SC\_{Trat} = 2.835\\), \\(SC\_E = 0.628\\), \\(F\_0 = 20.33\\).

## Bloque E: El modelo lineal y el teorema de Cochran

19. Demuestre que el proyector \\(\mathbf{P} = \mathbf{X}(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\\) no cambia si \\(\mathbf{X}\\) se sustituye por \\(\mathbf{X}\mathbf{C}\\), con \\(\mathbf{C}\\) invertible. Concluya que la tabla de ANOVA no depende de la parametrización elegida.
20. En el modelo de efectos con matriz \\(\mathbf{X}\_\*\\) (Sección 2.5.1), exhiba dos vectores de parámetros \\((\mu, \tau\_1, \dots, \tau\_k)\\) distintos que den la misma media \\(\mathbb{E}[\mathbf{Y}]\\) y distinto valor de \\(\tau\_1\\). Concluya que \\(\tau\_1\\) no es estimable y demuestre que \\(\tau\_1 - \tau\_2\\) sí lo es.
21. Use la Proposición 2.9 para calcular \\(\mathbb{E}[SC\_T]\\) en el modelo de la Definición 2.2 y compruebe que es la suma de \\(\mathbb{E}[SC\_{Trat}]\\) y \\(\mathbb{E}[SC\_E]\\).
22. Sea \\(\mathbf{Z} \sim \mathcal{N}\_N(\mathbf{0}, \mathbf{I})\\) y \\(\mathbf{A}\\) un proyector ortogonal de rango \\(q\\). Demuestre que \\(\mathbb{E}[\mathbf{Z}^{\top}\mathbf{A}\mathbf{Z}] = q\\) y \\(\operatorname{Var}(\mathbf{Z}^{\top}\mathbf{A}\mathbf{Z}) = 2q\\).
23. Demuestre que si \\(\mathbf{A}\\) y \\(\mathbf{B}\\) son proyectores ortogonales con \\(\mathbf{A}\mathbf{B} = \mathbf{0}\\), entonces \\(\mathbf{A} + \mathbf{B}\\) es un proyector ortogonal y su rango es la suma de los rangos. Aplique el resultado a \\(\mathbf{P}\_1 + (\mathbf{P} - \mathbf{P}\_1)\\).

## Bloque F: Transformaciones y efectos aleatorios

24. Use el método delta para mostrar que si \\(Y\\) es binomial con proporción \\(p\\) y \\(m\\) ensayos, la transformación \\(h(y) = \arcsin\sqrt{y/m}\\) tiene varianza aproximada \\(1/(4m)\\), que no depende de \\(p\\).
25. Muestre que la transformación de Box–Cox \\(y^{(\lambda)}\\) de la Sección 2.3.7 tiende a \\(\dot{y}\ln y\\) cuando \\(\lambda \to 0\\).
26. Para cada situación, proponga una transformación y justifíquela: (a) número de frutos dañados por caja; (b) tiempo hasta la aparición de mohos, cuya desviación estándar es proporcional a la media; (c) porcentaje de semillas germinadas de 50 sembradas.
27. Cinco operadores elegidos al azar miden tres veces el diámetro (mm) de la misma pieza:

    | Operador | Mediciones |
    |---|---|
    | 1 | 50.2, 50.6, 50.1 |
    | 2 | 49.6, 49.9, 49.4 |
    | 3 | 50.8, 51.0, 50.5 |
    | 4 | 50.1, 49.8, 50.3 |
    | 5 | 49.9, 50.4, 50.0 |

    (a) Pruebe \\(H\_0: \sigma\_\tau^2 = 0\\). (b) Estime los componentes de varianza. (c) ¿Qué proporción de la variabilidad de la medición se debe a los operadores? En el lenguaje de la metrología, ¿el problema principal es de repetibilidad o de reproducibilidad?
28. Demuestre que en el modelo de efectos aleatorios \\(\operatorname{Corr}(Y\_{ij}, Y\_{ij'}) = \rho\\) para \\(j \neq j'\\), y que \\(\operatorname{Var}(\bar{Y}\_{\cdot\cdot}) = (\sigma^2 + n\sigma\_\tau^2)/(an)\\).
29. Para conteos de colonias cuya varianza es proporcional a la media, la transformación recomendada es:
    - A) \\(\ln y\\)
    - B) \\(1/y\\)
    - C) \\(\sqrt{y}\\)
    - D) \\(y^2\\)
30. En un modelo de un factor aleatorio con \\(CM\_{Trat} = 12\\), \\(CM\_E = 4\\) y \\(n = 4\\), la estimación de \\(\sigma\_\tau^2\\) es:
    - A) 2
    - B) 3
    - C) 8
    - D) 0.67

*Respuestas de los reactivos del Bloque F:* 29 C, 30 A.

*Resultados para verificar.* Ejercicio 27: \\(F\_0 = 7.69\\) (\\(p = 0.004\\)), \\(\hat{\sigma}^2 = 0.066\\), \\(\hat{\sigma}\_\tau^2 = 0.147\\).

## Proyecto de la unidad

Diseñe, ejecute y analice un experimento de un factor con al menos cuatro tratamientos, siguiendo la Práctica de laboratorio de la Sección 2.7. Antes de tomar los datos, calcule el número de réplicas necesario a partir de un experimento piloto de dos réplicas por tratamiento. El reporte final debe incluir la justificación del tamaño de muestra, la tabla de ANOVA, la verificación de supuestos, las comparaciones múltiples con el método que considere más adecuado y una conclusión en el lenguaje del problema.
