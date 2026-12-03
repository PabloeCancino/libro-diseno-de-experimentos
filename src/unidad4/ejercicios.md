# Ejercicios y proyectos de la Unidad 4

## Bloque A: Conceptos y comparación con un factor a la vez

1. Demuestre que la Definición 4.3 de interacción es simétrica, es decir, que la mitad de la diferencia entre el efecto de \\(B\\) con \\(A\\) alto y el efecto de \\(B\\) con \\(A\\) bajo da el mismo valor.
2. Construya una tabla de medias de un factorial \\(2 \times 2\\) para cada uno de los casos siguientes y dibuje su gráfica de interacción: (a) sin interacción; (b) con interacción, sin que las líneas se crucen; (c) con interacción y efecto principal de \\(A\\) igual a cero.
3. Un proceso tiene cuatro factores de dos niveles que no interactúan. Calcule cuántas corridas necesita la estrategia de un factor a la vez para estimar cada efecto con la misma varianza que un factorial \\(2^4\\) sin réplicas. Compruebe su respuesta con el Corolario 4.1.
4. Explique por qué un factorial permite generalizar las conclusiones sobre un factor a un rango más amplio de condiciones que un experimento de un solo factor con los demás fijos. Relacione su respuesta con la validez externa de un estudio.

## Bloque B: Factoriales de dos y tres factores

5. Complete la demostración del Teorema 4.2 para \\(\mathbb{E}[CM\_{AB}]\\).
6. Se estudia la resistencia al desprendimiento (N) de tres adhesivos sobre dos tipos de superficie, con dos réplicas en orden aleatorio:

   | Adhesivo | Lisa | Rugosa |
   |---|---|---|
   | A1 | 12.1, 12.9 | 14.0, 14.6 |
   | A2 | 15.2, 14.4 | 15.6, 16.4 |
   | A3 | 13.0, 13.8 | 18.2, 17.4 |

   (a) Construya a mano la tabla de ANOVA. (b) Dibuje la gráfica de interacción. (c) Si la interacción es significativa, compare los adhesivos dentro de cada superficie con el HSD de Tukey. (d) Recomiende un adhesivo para cada superficie.
7. En el Ejemplo 4.3, suponga que se perdió una de las tres corridas de la combinación 75 °C y 3 mm. Ajuste el modelo con `statsmodels` usando sumas de cuadrados de tipo II y de tipo I en dos órdenes distintos. ¿Cuáles resultados cambian con el orden y por qué?
8. Escriba la tabla de signos de un factorial \\(2^3\\) y demuestre que las siete columnas son mutuamente ortogonales. Concluya que las siete sumas de cuadrados de la Sección 4.4.2 suman la suma de cuadrados de tratamientos.
9. Demuestre que en un factorial \\(2^k\\) con \\(n\\) réplicas, \\(SC = \text{Contraste}^2/(n2^k)\\) y \\(\text{Efecto} = \text{Contraste}/(n2^{k-1})\\). Verifique que para \\(k = 3\\) se obtienen las fórmulas de la Sección 4.4.2.
10. En el Ejemplo 4.4, calcule el efecto de la temperatura por separado para cada pretratamiento y compruebe que su semidiferencia es el efecto \\(TP\\).

## Bloque C: Transformaciones y efectos aleatorios

11. Use el método delta para mostrar que si \\(Y\\) es binomial con proporción \\(p\\) y \\(m\\) ensayos, la transformación \\(h(y) = \arcsin\sqrt{y/m}\\) tiene varianza aproximada \\(1/(4m)\\), que no depende de \\(p\\).
12. Muestre que la transformación de Box–Cox \\(y^{(\lambda)}\\) tiende a \\(\dot{y}\ln y\\) cuando \\(\lambda \to 0\\).
13. Para cada situación, proponga una transformación y justifíquela: (a) número de frutos dañados por caja; (b) tiempo hasta la aparición de mohos, cuya desviación estándar es proporcional a la media; (c) porcentaje de semillas germinadas de 50 sembradas.
14. Cinco operadores elegidos al azar miden tres veces el diámetro (mm) de la misma pieza:

    | Operador | Mediciones |
    |---|---|
    | 1 | 50.2, 50.6, 50.1 |
    | 2 | 49.6, 49.9, 49.4 |
    | 3 | 50.8, 51.0, 50.5 |
    | 4 | 50.1, 49.8, 50.3 |
    | 5 | 49.9, 50.4, 50.0 |

    (a) Pruebe \\(H\_0: \sigma\_\tau^2 = 0\\). (b) Estime los componentes de varianza. (c) ¿Qué proporción de la variabilidad de la medición se debe a los operadores? En el lenguaje de la metrología, ¿el problema principal es de repetibilidad o de reproducibilidad?
15. Demuestre que en el modelo de efectos aleatorios \\(\operatorname{Corr}(Y\_{ij}, Y\_{ij'}) = \rho\\) para \\(j \neq j'\\), y que \\(\operatorname{Var}(\bar{Y}\_{\cdot\cdot}) = (\sigma^2 + n\sigma\_\tau^2)/(an)\\).
16. En un factorial de dos factores aleatorios, demuestre que el estadístico \\(CM\_A/CM\_E\\) no tiene distribución \\(F\\) bajo \\(H\_0: \sigma\_\tau^2 = 0\\) cuando \\(\sigma\_{\tau\beta}^2 > 0\\). ¿Qué estadístico sí la tiene?

## Bloque D: Reactivos de opción múltiple

17. Un factorial \\(3 \times 4\\) con 2 réplicas tiene, para la interacción y el error, respectivamente:
    - A) 6 y 12 grados de libertad
    - B) 6 y 24 grados de libertad
    - C) 12 y 12 grados de libertad
    - D) 5 y 18 grados de libertad
18. En un factorial de dos factores, la interacción es significativa y el efecto principal de \\(B\\) no lo es. La conclusión correcta es:
    - A) \\(B\\) no influye en la respuesta y puede fijarse en cualquier nivel.
    - B) El efecto de \\(B\\) depende del nivel de \\(A\\), y se analiza con las medias de celda.
    - C) Debe eliminarse la interacción del modelo para probar \\(B\\) correctamente.
    - D) El experimento es inválido porque los resultados son contradictorios.
19. Si en un \\(2^2\\) las medias son \\(\bar{y}\_{--} = 10\\), \\(\bar{y}\_{+-} = 14\\), \\(\bar{y}\_{-+} = 12\\) y \\(\bar{y}\_{++} = 20\\), el efecto de la interacción \\(AB\\) es:
    - A) 2
    - B) 4
    - C) 6
    - D) 8
20. Para conteos de colonias cuya varianza es proporcional a la media, la transformación recomendada es:
    - A) \\(\ln y\\)
    - B) \\(1/y\\)
    - C) \\(\sqrt{y}\\)
    - D) \\(y^2\\)
21. En un modelo de un factor aleatorio con \\(CM\_{Trat} = 12\\), \\(CM\_E = 4\\) y \\(n = 4\\), la estimación de \\(\sigma\_\tau^2\\) es:
    - A) 2
    - B) 3
    - C) 8
    - D) 0.67
22. En un factorial de dos factores con \\(A\\) fijo y \\(B\\) aleatorio (modelo restringido), el efecto de \\(A\\) se prueba contra:
    - A) \\(CM\_E\\)
    - B) \\(CM\_B\\)
    - C) \\(CM\_{AB}\\)
    - D) \\(CM\_B + CM\_{AB} - CM\_E\\)

*Respuestas del Bloque D:* 17 A, 18 B, 19 A, 20 C, 21 A, 22 C.

*Resultados para verificar.* Ejercicio 6: \\(SC\_{Adh} = 11.84\\), \\(SC\_{Sup} = 18.25\\), \\(SC\_{AB} = 5.79\\), \\(CM\_E = 0.297\\) con 6 gl; la interacción es significativa (\\(p = 0.013\\)). Ejercicio 14: \\(F\_0 = 7.69\\) (\\(p = 0.004\\)), \\(\hat{\sigma}^2 = 0.066\\), \\(\hat{\sigma}\_\tau^2 = 0.147\\).

## Proyecto de la unidad

Elija un proceso que pueda reproducir con recursos modestos (secado de una fruta o verdura, germinación de semillas, tiempo de disolución de una tableta, resistencia de un puente de papel) e identifique dos o tres factores que crea que influyen en la respuesta, al menos uno con más de dos niveles. Diseñe un factorial completo con dos réplicas, aleatorice el orden de las corridas y ejecútelo. El reporte debe incluir la justificación de los niveles elegidos, el registro de corridas en su orden real, la tabla de ANOVA, las gráficas de interacción, la verificación de supuestos (con una transformación si hace falta), el análisis de efectos simples cuando haya interacción y una recomendación de operación. Discuta además qué habría concluido con la estrategia de un factor a la vez partiendo de la condición que usaba antes del experimento.
