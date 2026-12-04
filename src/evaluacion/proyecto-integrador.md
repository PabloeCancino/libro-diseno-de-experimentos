# Proyecto integrador

El proyecto integrador es la evidencia principal de la competencia del curso: diseñar un experimento, ejecutarlo con integridad, analizarlo con el modelo adecuado y justificar matemáticamente cada paso. Se realiza en equipos de tres o cuatro estudiantes a lo largo del semestre y recoge los proyectos de unidad de los capítulos anteriores en un solo trabajo.

## Requisitos del experimento

- Un proceso real que el equipo pueda reproducir con recursos modestos, en el laboratorio, la cocina, el campo o la computadora.
- Al menos dos factores, uno de ellos con más de dos niveles o, si todos son cuantitativos, con puntos centrales.
- Al menos una fuente de variación ajena a los tratamientos que se controle por bloqueo, o una justificación escrita de por qué no hace falta.
- Un número de réplicas calculado con la potencia de la prueba \\(F\\) (Sección 2.4) a partir de un experimento piloto o de información previa.

## Etapas y entregables

| Etapa | Momento sugerido | Entregable |
|---|---|---|
| 1. Protocolo | Al terminar la Unidad 2 | Documento de tres a cinco cuartillas con la pregunta de investigación, la unidad experimental, los factores y sus niveles, la variable de respuesta y su forma de medición, el diseño elegido y su justificación, el cálculo del tamaño de muestra, el plan de aleatorización con su semilla y el **plan de análisis**, escrito antes de tomar los datos. Incluye la lista de verificación ética de esta página. |
| 2. Ejecución | Durante las Unidades 3 y 4 | Bitácora con el orden real de las corridas, las condiciones de cada una, los incidentes y cualquier desviación del protocolo, con su motivo. Archivo de datos crudos en formato CSV. |
| 3. Análisis | Al terminar la Unidad 4 | Cuaderno de Python reproducible que, a partir del CSV crudo, produce todas las tablas y gráficas del reporte. |
| 4. Reporte y defensa | Final del semestre | Reporte escrito con estructura de artículo breve y presentación oral de 15 minutos ante el grupo, seguida de preguntas. |

## Contenido del reporte

1. Planteamiento del problema y objetivo.
2. Diseño: unidades experimentales, factores, niveles, bloques, aleatorización y tamaño de muestra.
3. Modelo estadístico escrito explícitamente, con sus supuestos y la tabla de grados de libertad y de cuadrados medios esperados derivada para el diseño usado.
4. Análisis: tabla de ANOVA, verificación de supuestos, transformaciones si hicieron falta, comparaciones múltiples o análisis de efectos, y estimación de las magnitudes de interés con intervalos de confianza.
5. Discusión: conclusión en el lenguaje del problema, limitaciones, validez interna y externa, y el experimento que haría a continuación.
6. Declaración de desviaciones respecto del protocolo y de los análisis que no estaban en el plan.

## Lista de verificación ética

La Sección 1.4.6 resume los principios de integridad en la experimentación. En el protocolo, cada equipo responde por escrito:

- ¿El experimento involucra personas, animales o datos personales? Si es así, ¿qué consentimiento o autorización se requiere y quién la otorga? Un experimento con personas, aun una prueba de degustación, requiere consentimiento informado y la opción de retirarse.
- ¿Existe algún riesgo para la seguridad de quienes ejecutan el experimento o para el ambiente? ¿Cómo se mitiga y cómo se desechan los residuos?
- ¿El plan de análisis quedó fijado antes de ver los datos? Los análisis añadidos después se reportan como exploratorios.
- ¿Se reportarán todas las corridas, incluidas las fallidas y los datos atípicos, con la razón de cualquier exclusión?
- ¿Quién es dueño de los datos y cómo se citarán las fuentes de información, el software y cualquier herramienta de apoyo utilizada?

## Rúbrica

| Criterio | Peso | Desempeño sobresaliente |
|---|---|---|
| Protocolo y diseño | 20 % | El diseño responde a la pregunta, controla las fuentes de variación relevantes y el tamaño de muestra está justificado con un cálculo de potencia. |
| Ejecución e integridad de los datos | 15 % | La bitácora permite reconstruir cada corrida; la aleatorización se respetó y las desviaciones están documentadas. |
| Análisis estadístico | 25 % | El modelo es el adecuado al diseño, los supuestos se verificaron y las conclusiones se apoyan en el análisis, con magnitudes e intervalos. |
| Fundamentación matemática | 15 % | El modelo, los grados de libertad, los cuadrados medios esperados y la construcción de cada prueba \\(F\\) se derivan correctamente para el diseño usado. |
| Ética y reproducibilidad | 10 % | La lista de verificación está completa y bien argumentada; el cuaderno reproduce todos los resultados a partir de los datos crudos. |
| Comunicación | 15 % | El reporte es claro y conciso, las gráficas son legibles y la defensa oral muestra dominio de las decisiones tomadas. |

Se recomienda que el proyecto integrador represente el 30 % de la calificación del curso.
