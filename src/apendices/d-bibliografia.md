# Apéndice D. Bibliografía comentada

Esta bibliografía reúne las obras del programa de la unidad de aprendizaje CBIMAT-264 y las referencias en las que se apoya el desarrollo del libro. El comentario de cada entrada indica para qué conviene consultarla.

## D.1 Bibliografía del programa

- **Gutiérrez Pulido, H. y De la Vara Salazar, R.** (2012). *Análisis y diseño de experimentos* (3a ed.). McGraw-Hill.
  *Comentario:* Texto en español con fuerte orientación a la industria mexicana. Sus ejemplos de procesos de manufactura y su tratamiento de los diseños factoriales y de superficie de respuesta complementan bien las Unidades 4 y 5. La edición de 2008 que también cita el programa cubre los mismos temas.

- **Montgomery, D. C.** (2005). *Diseño y análisis de experimentos* (2a ed.). Limusa Wiley.
  *Comentario:* La referencia de estudio principal del curso. Los capítulos sobre el experimento de un factor, los diseños de bloques, los factoriales y los factoriales \\(2^k\\) siguen el mismo orden que este libro, y sus tablas de cuadrados medios esperados son el punto de partida de la Sección 4.7.

- **Melo, O. O., López, L. A. y Melo, S. E.** (2020). *Diseño de experimentos. Métodos y aplicaciones* (2a ed.). Universidad Nacional de Colombia.
  *Comentario:* Obra de nivel más matemático que las anteriores, con un tratamiento cuidadoso del modelo lineal, las sumas de cuadrados de distintos tipos y los modelos mixtos. Útil para profundizar en las demostraciones de las Unidades 2 a 4.

- **Salas, V.** (2018). *Diseño de experimentos con software estadístico*.
  *Comentario:* Enfocado en la ejecución de los análisis con paquetes estadísticos. Sirve como contraste con los laboratorios en Python de este libro.

- **Levin, R. I. y Rubin, D. S.** (2004). *Estadística para administración y economía* (7a ed.). Pearson Educación.
  *Comentario:* Repaso accesible de inferencia básica (pruebas de hipótesis, distribuciones t, F y ji cuadrada) para quien necesite reforzar los prerrequisitos de la Unidad 2.

- **Mason, R. D.** (2003). *Estadística para administración y economía* (10a ed.). Alfaomega.
  *Comentario:* Cumple la misma función de repaso que el anterior; su capítulo de análisis de varianza ofrece ejemplos sencillos para una primera lectura.

## D.2 Obras clásicas y de consulta avanzada

- **Fisher, R. A.** (1935). *The Design of Experiments*. Oliver and Boyd.
  *Comentario:* El libro que fundó la disciplina. Contiene el experimento de la dama que prueba el té, la justificación de la aleatorización como base de la inferencia y los primeros cuadros latinos aplicados a la agricultura. Su lectura da sentido histórico a la Unidad 1.

- **Box, G. E. P., Hunter, J. S. y Hunter, W. G.** (2005). *Statistics for Experimenters: Design, Innovation, and Discovery* (2a ed.). Wiley.
  *Comentario:* Insuperable en la enseñanza de la experimentación secuencial, los factoriales de dos niveles, las fracciones y la interpretación gráfica de efectos. Es la mejor lectura complementaria para la Unidad 5.

- **Montgomery, D. C.** (2017). *Design and Analysis of Experiments* (9a ed.). Wiley.
  *Comentario:* Edición en inglés más reciente del texto del programa. Incorpora el método de Lenth, el análisis por REML y ejemplos actualizados.

- **Dean, A., Voss, D. y Draguljić, D.** (2017). *Design and Analysis of Experiments* (2a ed.). Springer.
  *Comentario:* Tratamiento riguroso con énfasis en contrastes y en la planeación del tamaño de muestra. Recomendable para los ejercicios de demostración de las Unidades 2 y 4.

- **Wu, C. F. J. y Hamada, M. S.** (2009). *Experiments: Planning, Analysis, and Optimization* (2a ed.). Wiley.
  *Comentario:* Referencia de nivel de posgrado sobre factoriales fraccionados, mínima aberración y los principios de jerarquía, esparcimiento y herencia de efectos.

- **Kuehl, R. O.** (2001). *Diseño de experimentos: principios estadísticos de diseño y análisis de investigación* (2a ed.). Thomson Learning.
  *Comentario:* Texto en español con ejemplos de ciencias biológicas y agronómicas, cercanos al ejemplo conductor de este libro. Buen tratamiento de los diseños de bloques y de los modelos con efectos aleatorios.

## D.3 Artículos citados en el texto

- **Box, G. E. P. y Cox, D. R.** (1964). An analysis of transformations. *Journal of the Royal Statistical Society, Series B*, 26(2), 211–252.
  *Comentario:* Artículo original de la transformación de la Sección 4.5.2.

- **Daniel, C.** (1959). Use of half-normal plots in interpreting factorial two-level experiments. *Technometrics*, 1(4), 311–341.
  *Comentario:* Origen de la gráfica seminormal de la Sección 5.1.3.

- **Lenth, R. V.** (1989). Quick and easy analysis of unreplicated factorials. *Technometrics*, 31(4), 469–473.
  *Comentario:* Propone el pseudoerror estándar que se usa en el Ejemplo 5.1. Es breve y muy legible.

- **Tukey, J. W.** (1949). One degree of freedom for non-additivity. *Biometrics*, 5(3), 232–242.
  *Comentario:* La prueba de no aditividad mencionada en la Sección 4.3.6.

## D.4 Software

- **Seabold, S. y Perktold, J.** (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96.
  *Comentario:* Referencia de la biblioteca que ajusta los modelos de todos los laboratorios. Su documentación en línea describe las fórmulas, `anova_lm` y `mixedlm`.

- **Virtanen, P. et al.** (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
  *Comentario:* Referencia de `scipy.stats`, de donde provienen las distribuciones, las pruebas de supuestos y las tablas del Apéndice A.
