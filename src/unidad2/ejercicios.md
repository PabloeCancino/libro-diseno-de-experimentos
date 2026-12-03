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
13. Demuestre que el parámetro de no centralidad del Teorema 2.5 se puede escribir como \\(\lambda = \frac{n}{\sigma^2}\sum\_{i}(\mu\_i - \bar{\mu})^2\\), con \\(\bar{\mu} = \frac{1}{k}\sum\_i \mu\_i\\).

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

## Proyecto de la unidad

Diseñe, ejecute y analice un experimento de un factor con al menos cuatro tratamientos, siguiendo la Práctica de laboratorio de la Sección 2.5. Antes de tomar los datos, calcule el número de réplicas necesario a partir de un experimento piloto de dos réplicas por tratamiento. El reporte final debe incluir la justificación del tamaño de muestra, la tabla de ANOVA, la verificación de supuestos, las comparaciones múltiples con el método que considere más adecuado y una conclusión en el lenguaje del problema.
