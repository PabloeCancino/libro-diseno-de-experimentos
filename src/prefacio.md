# Prefacio

Experimentar es intervenir deliberadamente un sistema para observar su respuesta. La estadística del siglo XX convirtió esa práctica antigua en una disciplina con reglas propias cuando Ronald A. Fisher, trabajando en la estación agrícola de Rothamsted en la década de 1920, formuló los principios de aleatorización, replicación y control local, y con ellos el análisis de varianza. Desde entonces el diseño de experimentos se ha extendido a la industria, la ingeniería de calidad, la agronomía, la biomedicina y, más recientemente, a los experimentos controlados en línea que sostienen buena parte de la economía digital.

Para el estudiante de matemáticas el diseño de experimentos tiene un interés doble. Por un lado es una aplicación directa de la probabilidad y la inferencia estadística que ya conoce: modelos lineales, distribuciones \\(\chi^2\\), \\(t\\) y \\(F\\), pruebas de hipótesis. Por otro, plantea preguntas que la inferencia por sí sola no responde, como cuántas observaciones tomar, en qué orden, bajo qué condiciones y con qué estructura, para que los datos resultantes permitan separar el efecto de los factores de interés del ruido experimental.

Este libro nace del curso *Diseño de Experimentos* (clave `CBIMAT-264`) del Programa Académico de Licenciatura en Matemáticas (PALMAT) de la Universidad Autónoma de Nayarit. Se concibe como libro de acompañamiento: el estudiante encontrará en él la exposición de cada tema del programa, ejemplos resueltos con todo detalle, laboratorios computacionales y actividades graduadas para el trabajo en clase y el estudio independiente.

## Organización del libro

El libro sigue el temario oficial de la unidad de aprendizaje:

1. **Unidad 1. Introducción al diseño de experimentos.** El lugar del diseño experimental en la investigación actual, el vocabulario básico (unidad experimental, factor, nivel, tratamiento, variable de respuesta, error experimental), las etapas de un experimento, las consideraciones prácticas para el uso de métodos estadísticos, los principios de aleatorización, replicación y bloqueo, y la clasificación de los diseños para elegir el adecuado a cada problema.
2. **Unidad 2. Experimentos con un solo factor.** El diseño completamente al azar y su análisis de varianza a partir del modelo de efectos fijos, las comparaciones múltiples (LSD de Fisher, Tukey, Duncan, Dunnett), la verificación de los supuestos de normalidad, homogeneidad de varianzas e independencia junto con las transformaciones que estabilizan la varianza, y la elección del tamaño de muestra mediante la potencia de la prueba. La unidad formula después el análisis de varianza como un modelo lineal, demuestra con el teorema de Cochran la distribución del estadístico \\(F\\) y presenta el modelo de efectos aleatorios con un factor.
3. **Unidad 3. Diseños de bloques.** El diseño de bloques completos al azar, el cuadro latino y el cuadro grecolatino como estrategias para controlar una, dos o tres fuentes de variación ajenas a los tratamientos.
4. **Unidad 4. Diseños factoriales.** La experimentación factorial frente a la estrategia de mover un factor a la vez, los diseños de dos y tres factores con sus interacciones, el diseño factorial general y los modelos aleatorios y mixtos con dos factores, con la estimación de componentes de varianza.
5. **Unidad 5 (complementaria). Diseños factoriales \\(2^k\\), fraccionados y superficie de respuesta.** El programa incluye entre sus saberes reconocer el diseño factorial \\(2^k\\) y construir diseños fraccionados para optimizar recursos; esta unidad los desarrolla como cierre del curso y da una introducción a la metodología de superficie de respuesta, que lleva del cribado de factores a la optimización de un proceso.

Las unidades 2 a 5 terminan con un laboratorio en Python que reproduce los análisis del texto con `pandas`, `SciPy` y `statsmodels`, y todas cierran con un bloque de ejercicios. Cierran la obra la guía del proyecto integrador del semestre, un auto-examen y cinco apéndices: tablas estadísticas, una guía rápida de Python para el diseño de experimentos, un banco de reactivos resueltos alineado con los contenidos del curso, una bibliografía comentada y un capítulo opcional de extensión sobre el análisis multivariado de varianza (MANOVA), con ejemplos en Python y en R.

## A quién está dirigido

El texto está pensado para estudiantes de sexto periodo de la Licenciatura en Matemáticas que han cursado probabilidad, estadística descriptiva e inferencial y elementos de muestreo. Se supone familiaridad con las distribuciones muestrales clásicas, las pruebas de hipótesis y los intervalos de confianza. Los conocimientos de Python necesarios se presentan en el Apéndice B.

## Agradecimientos

Este libro se apoya en la tradición de los textos de referencia en la materia, en particular los de Humberto Gutiérrez Pulido y Román de la Vara Salazar, y de Douglas C. Montgomery, así como en las notas, problemarios y prácticas de laboratorio desarrollados con los estudiantes de la Licenciatura en Matemáticas de la Universidad Autónoma de Nayarit.
