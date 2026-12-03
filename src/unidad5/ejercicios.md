# Ejercicios y proyectos de la Unidad 5

## Bloque A: Factoriales \\(2^k\\)

1. Demuestre que en un factorial \\(2^k\\) el producto elemento por elemento de las columnas de dos efectos distintos es la columna de otro efecto, y deduzca que toda columna de efecto tiene tantos signos positivos como negativos.
2. Demuestre que, con variables codificadas, el estimador de mínimos cuadrados de cada coeficiente del modelo de regresión de un \\(2^k\\) es la mitad del efecto correspondiente.
3. En un factorial \\(2^3\\) sin réplicas se obtuvieron, en orden estándar, las respuestas 22, 32, 35, 55, 44, 40, 60, 39. (a) Calcule los siete efectos. (b) Dibuje la gráfica de probabilidad normal de los efectos. (c) ¿Por qué el método de Lenth es poco confiable con solo siete efectos?
4. Verifique las cifras del método de Lenth del Ejemplo 5.1: \\(s\_0\\), \\(PSE\\), \\(ME\\) y \\(SME\\).
5. En el Ejemplo 5.1, escriba la tabla de ANOVA del factorial \\(2^3\\) en \\(A\\), \\(B\\), \\(C\\) que resulta de la proyección (Sección 5.1.5), con los dos niveles de \\(D\\) como réplicas. Compare su \\(CM\_E\\) con el del modelo reducido.
6. Un factorial \\(2^2\\) con cuatro puntos centrales dio las respuestas factoriales 39.3, 40.9, 40.0, 41.5 y las centrales 40.3, 40.5, 40.7, 40.2. Pruebe si hay curvatura con la Proposición 5.1.

## Bloque B: Diseños fraccionados

7. Escriba la fracción \\(2^{4-1}\\) con \\(I = -ABCD\\) y su estructura de alias. ¿Qué cambia respecto de la fracción con \\(I = +ABCD\\)?
8. Construya el diseño \\(2^{5-1}\_V\\) con \\(E = ABCD\\). Escriba los alias de los efectos principales y de las interacciones dobles, y explique por qué su resolución permite estimar ambos tipos de efectos.
9. Encuentre la relación definidora del \\(2^{7-4}\_{III}\\) de la tabla de la Sección 5.2.4. ¿Cuántas palabras tiene? ¿Con qué interacciones dobles se confunde el efecto \\(A\\)?
10. Muestre que la reflexión completa de un \\(2^{3-1}\_{III}\\) con \\(C = AB\\) da el factorial \\(2^3\\) completo, y que la de un \\(2^{7-4}\_{III}\\) da un diseño de 16 corridas de resolución IV.
11. Se quiere estudiar seis factores con a lo más 16 corridas, y se sospecha que la interacción entre los factores \\(A\\) y \\(B\\) puede ser importante. Con el \\(2^{6-2}\_{IV}\\) del Ejemplo 5.3, ¿qué otra interacción se confunde con \\(AB\\)? Proponga una asignación de letras a los factores reales que deje \\(AB\\) confundida con una interacción que considere improbable.
12. Demuestre que en una fracción \\(2^{k-p}\\) el número de alias de cada efecto es \\(2^p - 1\\) y que los \\(2^k - 1\\) efectos se reparten en \\(2^{k-p} - 1\\) cadenas de alias más la cadena de la media.

## Bloque C: Reactivos de opción múltiple

13. En un factorial \\(2^4\\) sin réplicas, el número de efectos que se pueden estimar es:
    - A) 4
    - B) 10
    - C) 15
    - D) 16
14. En una fracción \\(2^{5-1}\\) con \\(I = ABCDE\\), el alias de la interacción \\(AB\\) es:
    - A) \\(CD\\)
    - B) \\(CDE\\)
    - C) \\(ABCDE\\)
    - D) \\(E\\)
15. Un diseño de resolución III garantiza que:
    - A) Los efectos principales no se confunden con interacciones dobles.
    - B) Los efectos principales no se confunden entre sí.
    - C) Las interacciones dobles no se confunden entre sí.
    - D) No hay ningún efecto confundido.
16. Si en un factorial \\(2^3\\) con \\(n = 2\\) réplicas el contraste de \\(A\\) es 24, el efecto de \\(A\\) y su suma de cuadrados son:
    - A) 3 y 36
    - B) 6 y 36
    - C) 3 y 72
    - D) 6 y 72
17. El método de Lenth se usa para:
    - A) Elegir los generadores de un diseño fraccionado.
    - B) Juzgar qué efectos son activos en un factorial sin réplicas.
    - C) Probar la curvatura con puntos centrales.
    - D) Calcular el número de réplicas necesario.
18. La fracción \\(2^{6-2}\\) con \\(E = ABC\\) y \\(F = BCD\\) tiene resolución:
    - A) II
    - B) III
    - C) IV
    - D) V

*Respuestas del Bloque C:* 13 C, 14 B, 15 B, 16 A, 17 B, 18 C.

## Proyecto de la unidad

Elija un proceso con al menos cinco factores que puedan fijarse en dos niveles (por ejemplo, la preparación de un pan, una bebida o un adhesivo casero, el vuelo de un avión de papel o la resistencia de una estructura de popotes). Diseñe una fracción de resolución IV o mayor con no más de 16 corridas, escriba su relación definidora y su estructura de alias, y aleatorice el orden. Ejecute las corridas y analice los resultados con la gráfica seminormal y el método de Lenth. Con base en los factores activos y el principio de herencia, proponga un segundo experimento que resuelva la ambigüedad más importante que haya quedado, y justifique cuántas corridas adicionales requiere.
