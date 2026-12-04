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

## Bloque C: Modelos aleatorios y mixtos

11. En un factorial de dos factores aleatorios, demuestre que el estadístico \\(CM\_A/CM\_E\\) no tiene distribución \\(F\\) bajo \\(H\_0: \sigma\_\tau^2 = 0\\) cuando \\(\sigma\_{\tau\beta}^2 > 0\\). ¿Qué estadístico sí la tiene?
12. Un estudio de repetibilidad y reproducibilidad usa diez piezas y tres operadores, ambos elegidos al azar, y cada operador mide dos veces cada pieza en orden aleatorio. (a) Escriba la tabla de grados de libertad y de cuadrados medios esperados. (b) Indique contra qué cuadrado medio se prueba cada efecto. (c) Escriba los estimadores de los componentes de varianza y exprese con ellos la varianza de repetibilidad y la de reproducibilidad.

## Bloque D: Reactivos de opción múltiple

13. Un factorial \\(3 \times 4\\) con 2 réplicas tiene, para la interacción y el error, respectivamente:
    - A) 6 y 12 grados de libertad
    - B) 6 y 24 grados de libertad
    - C) 12 y 12 grados de libertad
    - D) 5 y 18 grados de libertad
14. En un factorial de dos factores, la interacción es significativa y el efecto principal de \\(B\\) no lo es. La conclusión correcta es:
    - A) \\(B\\) no influye en la respuesta y puede fijarse en cualquier nivel.
    - B) El efecto de \\(B\\) depende del nivel de \\(A\\), y se analiza con las medias de celda.
    - C) Debe eliminarse la interacción del modelo para probar \\(B\\) correctamente.
    - D) El experimento es inválido porque los resultados son contradictorios.
15. Si en un \\(2^2\\) las medias son \\(\bar{y}\_{--} = 10\\), \\(\bar{y}\_{+-} = 14\\), \\(\bar{y}\_{-+} = 12\\) y \\(\bar{y}\_{++} = 20\\), el efecto de la interacción \\(AB\\) es:
    - A) 2
    - B) 4
    - C) 6
    - D) 8
16. En un factorial de dos factores con \\(A\\) fijo y \\(B\\) aleatorio (modelo restringido), el efecto de \\(A\\) se prueba contra:
    - A) \\(CM\_E\\)
    - B) \\(CM\_B\\)
    - C) \\(CM\_{AB}\\)
    - D) \\(CM\_B + CM\_{AB} - CM\_E\\)

*Respuestas del Bloque D:* 13 A, 14 B, 15 A, 16 C.

*Resultados para verificar.* Ejercicio 6: \\(SC\_{Adh} = 11.84\\), \\(SC\_{Sup} = 18.25\\), \\(SC\_{AB} = 5.79\\), \\(CM\_E = 0.297\\) con 6 gl; la interacción es significativa (\\(p = 0.013\\)).

## Proyecto de la unidad

Elija un proceso que pueda reproducir con recursos modestos (secado de una fruta o verdura, germinación de semillas, tiempo de disolución de una tableta, resistencia de un puente de papel) e identifique dos o tres factores que crea que influyen en la respuesta, al menos uno con más de dos niveles. Diseñe un factorial completo con dos réplicas, aleatorice el orden de las corridas y ejecútelo. El reporte debe incluir la justificación de los niveles elegidos, el registro de corridas en su orden real, la tabla de ANOVA, las gráficas de interacción, la verificación de supuestos (con una transformación si hace falta), el análisis de efectos simples cuando haya interacción y una recomendación de operación. Discuta además qué habría concluido con la estrategia de un factor a la vez partiendo de la condición que usaba antes del experimento.
