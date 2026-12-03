# 1.2 Definiciones básicas en el diseño de experimentos

Esta sección fija el vocabulario del curso. Usaremos como ejemplo conductor el siguiente problema.

> **Ejemplo 1.1 (Deshidratado de mango).** Un laboratorio de alimentos desea comparar cuatro métodos de deshidratado de rebanadas de mango (secado solar, horno de convección, túnel de aire caliente y secado por infrarrojo). Prepara 24 charolas con rebanadas de la misma variedad y grosor, asigna seis charolas a cada método y, al final del proceso, mide el porcentaje de humedad residual de cada charola.

## 1.2.1 Unidad experimental, respuesta y error

**Definición 1.2 (Unidad experimental).** La *unidad experimental* es el objeto, individuo o porción de material al que se aplica un tratamiento de manera independiente y sobre el que se mide la respuesta. En el Ejemplo 1.1 la unidad experimental es la charola.

**Definición 1.3 (Variable de respuesta).** La *variable de respuesta* (o variable dependiente) es la característica de la unidad experimental que se mide para conocer el efecto de los tratamientos. En el ejemplo, la humedad residual en porcentaje.

Conviene distinguir la unidad experimental de la **unidad de observación**. Si de cada charola se midieran tres rebanadas, la rebanada sería la unidad de observación, pero la unidad experimental seguiría siendo la charola, porque el método se aplica a la charola completa. Las tres mediciones de una misma charola son **submuestras**, no réplicas, y tratarlas como réplicas independientes subestima el error experimental.

**Definición 1.4 (Error experimental).** El *error experimental* es la variación de la respuesta entre unidades experimentales que reciben el mismo tratamiento. Se debe a todas las fuentes de variación no controladas: heterogeneidad del material, pequeñas diferencias en la aplicación del tratamiento, errores de medición.

El error experimental no es una equivocación del investigador. Es la variabilidad natural contra la cual se comparan los efectos de los tratamientos: un efecto se declara real cuando es grande en relación con el error.

## 1.2.2 Factores, niveles y tratamientos

**Definición 1.5 (Factor).** Un *factor* es una variable de entrada que el investigador controla deliberadamente para estudiar su efecto sobre la respuesta. Los factores pueden ser **cualitativos** (método de secado, variedad, proveedor) o **cuantitativos** (temperatura, dosis, tiempo).

**Definición 1.6 (Niveles).** Los *niveles* de un factor son los valores o categorías que se le asignan en el experimento. En el Ejemplo 1.1 el factor «método» tiene cuatro niveles.

**Definición 1.7 (Tratamiento).** Un *tratamiento* es una combinación específica de niveles de los factores que se aplica a una unidad experimental. Con un solo factor, cada nivel es un tratamiento. Con dos factores, por ejemplo temperatura (60 °C, 70 °C) y tiempo (4 h, 6 h), hay \\(2 \times 2 = 4\\) tratamientos.

El programa de la unidad de aprendizaje pide distinguir entre tres clases de variables que intervienen en un experimento:

- **Variables independientes o factores de interés:** las que se manipulan para conocer su efecto.
- **Variables dependientes o de respuesta:** las que se miden.
- **Variables controladas (factores constantes):** las que podrían influir en la respuesta pero se mantienen fijas durante el experimento para que no contaminen la comparación. En el ejemplo, la variedad de mango y el grosor de las rebanadas.

A estas se agregan los **factores de ruido** o **perturbadores**: variables que influyen en la respuesta y que no pueden o no conviene fijar, como la humedad ambiental o el día en que se procesa cada charola. Los capítulos siguientes muestran dos maneras de tratarlos: la aleatorización, que los reparte al azar entre los tratamientos, y el bloqueo, que los incorpora al diseño.

## 1.2.3 Réplica y corrida

**Definición 1.8 (Réplica).** Una *réplica* es una aplicación independiente de un tratamiento a una unidad experimental distinta. Si cada método se aplica a seis charolas, el experimento tiene seis réplicas por tratamiento.

**Definición 1.9 (Corrida).** Una *corrida* o *prueba* es cada ejecución del experimento sobre una unidad experimental. El Ejemplo 1.1 consta de \\(N = 4 \times 6 = 24\\) corridas.

Una réplica genuina repite *todo* el procedimiento: preparación de la unidad, aplicación del tratamiento y medición. Medir dos veces la misma charola es una **repetición de la medición**, que informa sobre el error del instrumento pero no sobre la variación entre unidades.

## 1.2.4 Efecto de un tratamiento

Sea \\(\mu\_i\\) la respuesta media que se obtendría si todas las unidades recibieran el tratamiento \\(i\\), y \\(\mu\\) el promedio de las \\(\mu\_i\\). El **efecto** del tratamiento \\(i\\) se define como

\\[
\tau\_i = \mu\_i - \mu, \qquad i = 1, \dots, k.
\\]

Por construcción, \\(\sum\_{i=1}^k \tau\_i = 0\\). Decir que el factor no tiene efecto equivale a decir que \\(\tau\_1 = \tau\_2 = \cdots = \tau\_k = 0\\). Esta formulación es la base del modelo que se desarrolla en la Unidad 2.

> **Actividad 1.2.** Para cada uno de los siguientes experimentos identifique la unidad experimental, la variable de respuesta, el o los factores con sus niveles, el número de tratamientos y una variable que convenga mantener controlada: (a) comparación de tres marcas de cemento en la resistencia de cilindros de concreto; (b) efecto de dos temperaturas y tres tiempos de horneado en la dureza de un pan; (c) comparación de dos métodos de enseñanza en las calificaciones de cuatro grupos de bachillerato.
