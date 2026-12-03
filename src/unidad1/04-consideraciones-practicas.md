# 1.4 Consideraciones prácticas sobre el uso de métodos estadísticos

Los métodos estadísticos son herramientas poderosas, pero su utilidad depende de cómo se integran con el conocimiento del problema. Esta sección reúne advertencias que la experiencia ha vuelto clásicas.

## 1.4.1 El conocimiento no estadístico es indispensable

La estadística no elige los factores ni explica los mecanismos. Quien conoce el proceso sabe qué variables pueden influir, qué intervalos de operación son razonables y qué resultados serían absurdos. El diseño de un experimento debe ser un trabajo conjunto entre el especialista del área y quien domina los métodos estadísticos, y en muchos casos esas dos funciones recaen en la misma persona.

## 1.4.2 Diseño y análisis tan simples como sea posible

Un diseño sencillo, bien ejecutado y analizado con un modelo adecuado suele ser más útil que uno complicado mal ejecutado. Si el problema lo permite, conviene preferir diseños balanceados (mismo número de réplicas por tratamiento), cuyo análisis es más robusto y cuya interpretación es más clara.

## 1.4.3 Significancia estadística y significancia práctica

**Definición 1.10 (Significancia estadística).** Un resultado es *estadísticamente significativo* al nivel \\(\alpha\\) cuando el estadístico de prueba cae en la región de rechazo de \\(H\_0\\), es decir, cuando la probabilidad de observar un resultado igual o más extremo bajo \\(H\_0\\) (el valor \\(p\\)) es menor que \\(\alpha\\).

Con suficientes réplicas, casi cualquier diferencia, por pequeña que sea, resulta estadísticamente significativa. Por eso toda conclusión debe acompañarse de la **magnitud** del efecto (diferencia de medias, intervalo de confianza) y de una valoración de su importancia práctica.

## 1.4.4 Los experimentos son iterativos

Rara vez un solo experimento responde todas las preguntas. Una estrategia razonable es comenzar con un experimento de **cribado** que identifique los factores importantes entre muchos candidatos, continuar con experimentos que caractericen esos factores y terminar con experimentos de **optimización** en la región prometedora. Por esta razón se recomienda no gastar más de una cuarta parte de los recursos disponibles en el primer experimento.

## 1.4.5 Validez interna y validez externa

Un experimento tiene **validez interna** cuando sus conclusiones sobre las unidades estudiadas son correctas; la aleatorización y la replicación la protegen. Tiene **validez externa** cuando sus conclusiones se pueden extender a otras unidades, lugares o momentos; esto depende de qué tan representativas sean las unidades experimentales y las condiciones del experimento. Fijar demasiadas variables aumenta la precisión pero puede reducir la validez externa: un resultado obtenido con una sola variedad de mango no necesariamente vale para otra.

## 1.4.6 Ética y honestidad en la experimentación

El programa de la unidad de aprendizaje pide formar una actitud responsable y ética. En experimentación esto significa, como mínimo:

- No descartar datos «incómodos» sin una razón documentada e independiente del resultado.
- No probar muchos análisis distintos y reportar solo el que da significancia.
- Reportar el diseño, el número de réplicas y los supuestos verificados, para que otros puedan evaluar y reproducir el trabajo.
- En experimentos con personas o animales, respetar los protocolos de consentimiento y bienestar aprobados por un comité de ética.

> **Actividad 1.4.** Un estudiante reporta: «Comparé dos fertilizantes en 200 macetas por tratamiento y encontré una diferencia significativa (\\(p = 0.03\\)) de 0.4 cm en la altura promedio de las plantas». Discuta en grupo si este resultado justifica recomendar uno de los fertilizantes. ¿Qué información adicional pediría?
