# 1.1 El diseño de experimentos hoy

## 1.1.1 Observar y experimentar

Hay dos maneras de obtener datos sobre un fenómeno. En un **estudio observacional** el investigador registra lo que ocurre sin intervenir: anota la temperatura, el rendimiento de una parcela o el número de piezas defectuosas tal como se presentan. En un **experimento** el investigador decide las condiciones: fija la temperatura del horno, asigna la dosis de fertilizante a cada parcela, elige qué máquina procesa cada lote, y después mide la respuesta.

La diferencia tiene consecuencias inferenciales serias. Si en un estudio observacional las parcelas que recibieron más fertilizante rinden más, no sabemos si el efecto se debe al fertilizante o a que los agricultores que más fertilizan también riegan mejor, siembran antes o tienen mejores suelos. Las variables que se mueven junto con la que nos interesa y que también influyen en la respuesta se llaman **variables confusoras**. La intervención deliberada, acompañada de la asignación aleatoria de las condiciones, rompe el vínculo entre la variable de interés y las confusoras, y por eso el experimento es la vía más directa para establecer relaciones de causa y efecto.

**Definición 1.1 (Diseño de experimentos).** El *diseño de experimentos* es la planeación de un conjunto de pruebas en las que se modifican de manera deliberada una o más variables de entrada de un proceso o sistema, con el fin de observar e identificar las razones de los cambios en la variable de salida, de modo que los datos obtenidos puedan analizarse con métodos estadísticos que conduzcan a conclusiones válidas y objetivas.

La definición contiene tres ideas que recorren el curso. La primera es la *planeación*: el diseño se decide antes de tomar los datos, y un análisis posterior no repara un mal diseño. La segunda es la *modificación deliberada* de las entradas. La tercera es el *análisis estadístico*, que permite separar el efecto de las entradas de la variación aleatoria que acompaña a toda medición.

## 1.1.2 Una breve historia

El diseño de experimentos como disciplina estadística nace en la Estación Experimental de Rothamsted, en Inglaterra, donde Ronald A. Fisher trabajó a partir de 1919 con los registros de ensayos agrícolas acumulados durante décadas. Fisher advirtió que muchos de esos ensayos no permitían conclusiones confiables porque las parcelas se asignaban a los tratamientos de manera sistemática y porque no había forma de estimar el error experimental. De ese trabajo surgieron el análisis de varianza, los principios de aleatorización, replicación y control local, y los diseños de bloques y factoriales, que presentó en *Statistical Methods for Research Workers* (1925) y *The Design of Experiments* (1935).

A mediados del siglo XX, George E. P. Box y sus colaboradores llevaron estas ideas a la industria química con la metodología de superficies de respuesta, orientada a encontrar las condiciones óptimas de operación de un proceso. En las décadas de 1970 y 1980, Genichi Taguchi difundió en Japón y luego en Occidente el uso de diseños factoriales fraccionados para la ingeniería de calidad y el diseño robusto de productos.

## 1.1.3 Campos de aplicación actuales

Hoy el diseño de experimentos se usa en casi cualquier disciplina que pueda manipular las condiciones de su objeto de estudio:

- **Agronomía y ciencias de los alimentos.** Comparación de variedades, dosis de fertilizantes, métodos de riego, procesos de conservación y deshidratado de frutas.
- **Industria y manufactura.** Ajuste de parámetros de máquinas, reducción de defectos, mejora de rendimientos y tiempos de ciclo.
- **Biomedicina.** Ensayos clínicos controlados y aleatorizados, la forma más exigente de evidencia sobre la eficacia de un tratamiento.
- **Ingeniería de software y comercio electrónico.** Experimentos controlados en línea (pruebas A/B) en los que se asigna aleatoriamente a los usuarios a dos o más versiones de una página o algoritmo.
- **Ciencias sociales y educación.** Evaluación de intervenciones didácticas y programas públicos mediante asignación aleatoria.

En todos los casos la pregunta de fondo es la misma: si cambio esta condición, ¿cambia la respuesta, cuánto y con qué certeza puedo afirmarlo?

## 1.1.4 El lugar del curso en la formación matemática

El diseño de experimentos se apoya en lo que el estudiante ya conoce de probabilidad e inferencia: variables aleatorias, distribución normal, distribuciones \\(\chi^2\\), \\(t\\) y \\(F\\), estimación puntual y por intervalos, y pruebas de hipótesis. Lo que agrega es la pregunta previa a la inferencia: **cómo deben generarse los datos** para que la inferencia sea posible y eficiente. Desde el punto de vista matemático, casi todos los modelos del curso son casos particulares del modelo lineal \\(\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}\\), y el análisis de varianza es una descomposición de \\(\\|\mathbf{Y} - \bar{Y}\mathbf{1}\\|^2\\) en sumas de cuadrados ortogonales.

> **Actividad 1.1.** Busque en la prensa o en una revista de divulgación una afirmación del tipo «X causa Y» (por ejemplo, sobre un alimento, un medicamento o un método de estudio). Determine si la evidencia que la respalda proviene de un estudio observacional o de un experimento, e identifique al menos una variable confusora que podría explicar la relación.
