# 1.5 Principios básicos: aleatorización, replicación y bloqueo

Fisher resumió las condiciones para que un experimento permita conclusiones válidas en tres principios. Cada uno resuelve un problema distinto y los tres se combinan en todos los diseños del curso.

## 1.5.1 Replicación

La replicación tiene dos funciones. Primero, permite **estimar el error experimental**: sin réplicas no hay manera de saber cuánto varía la respuesta entre unidades tratadas igual y, por lo tanto, no hay contra qué comparar las diferencias entre tratamientos. Segundo, **mejora la precisión** de las estimaciones.

**Proposición 1.1.** Sean \\(Y\_1, \dots, Y\_n\\) las respuestas de \\(n\\) réplicas independientes de un tratamiento, con \\(\mathbb{E}[Y\_j] = \mu\_i\\) y \\(\text{Var}(Y\_j) = \sigma^2\\). Entonces la media muestral \\(\bar{Y}\\) es un estimador insesgado de \\(\mu\_i\\) con

\\[
\text{Var}(\bar{Y}) = \frac{\sigma^2}{n}.
\\]

*Demostración.* Por la linealidad de la esperanza, \\(\mathbb{E}[\bar{Y}] = \frac{1}{n}\sum\_{j=1}^n \mathbb{E}[Y\_j] = \mu\_i\\). Por la independencia, la varianza de la suma es la suma de las varianzas:

\\[
\text{Var}(\bar{Y}) = \frac{1}{n^2}\sum\_{j=1}^n \text{Var}(Y\_j) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}. \qquad \blacksquare
\\]

**Corolario 1.2.** La diferencia entre las medias de dos tratamientos con \\(n\\) réplicas cada uno tiene varianza \\(\text{Var}(\bar{Y}\_1 - \bar{Y}\_2) = 2\sigma^2/n\\), de modo que su error estándar disminuye en proporción a \\(1/\sqrt{n}\\).

El corolario muestra que la precisión mejora con rendimientos decrecientes: para reducir a la mitad el error estándar hay que cuadruplicar el número de réplicas. La Sección 2.4 trata cómo elegir \\(n\\).

## 1.5.2 Aleatorización

**Definición 1.11 (Aleatorización).** *Aleatorizar* es asignar los tratamientos a las unidades experimentales, y determinar el orden en que se ejecutan las corridas, mediante un mecanismo aleatorio en el que cada asignación posible tenga la misma probabilidad.

La aleatorización cumple dos funciones:

1. **Protege contra sesgos.** Si las seis charolas del método solar se procesaran todas el lunes y las del infrarrojo el viernes, una diferencia de humedad ambiental entre esos días se confundiría con el efecto del método. Al aleatorizar, las variables no controladas se reparten al azar entre los tratamientos y, en promedio, no favorecen a ninguno.
2. **Justifica el modelo probabilístico.** Los procedimientos de inferencia suponen que los errores son variables aleatorias independientes. Cuando cada unidad recibe su tratamiento y se mide de manera independiente, la aleatorización hace razonable ese supuesto aun cuando existan fuentes de variación desconocidas. No corrige, en cambio, las dependencias que impone la estructura del experimento, como varias mediciones sobre la misma unidad o unidades que comparten un mismo equipo; esas se tratan con el diseño (bloques, submuestras) y con el modelo de análisis adecuado.

**Proposición 1.3.** En un experimento con \\(k\\) tratamientos y \\(n\\) réplicas de cada uno sobre \\(N = kn\\) unidades distintas, el número de asignaciones distintas de tratamientos a unidades es

\\[
\binom{N}{n, n, \dots, n} = \frac{N!}{(n!)^k}.
\\]

*Demostración.* Se elige el subconjunto de \\(n\\) unidades que recibe el tratamiento 1 de \\(\binom{N}{n}\\) maneras, luego el del tratamiento 2 entre las \\(N-n\\) restantes de \\(\binom{N-n}{n}\\) maneras, y así sucesivamente. El producto telescópico da el coeficiente multinomial. \\(\blacksquare\\)

Para el Ejemplo 1.1, con \\(N = 24\\) y \\(k = 4\\), hay \\(24!/(6!)^4 \approx 2.3 \times 10^{12}\\) asignaciones posibles. Aleatorizar es elegir una de ellas con probabilidad uniforme, lo que en la práctica se hace con una computadora:

```python
import numpy as np

rng = np.random.default_rng(seed=264)           # semilla para reproducibilidad
metodos = np.repeat(["Solar", "Conveccion", "Tunel", "Infrarrojo"], 6)
orden = rng.permutation(metodos)                # tratamiento de cada corrida
for corrida, metodo in enumerate(orden, start=1):
    print(f"Corrida {corrida:2d}: {metodo}")
```

## 1.5.3 Bloqueo

La aleatorización reparte el efecto de las variables de ruido, pero no lo elimina: esa variación queda en el error experimental y lo infla. Cuando una fuente de ruido es conocida y se puede identificar en cada unidad, conviene **bloquear**.

**Definición 1.12 (Bloque).** Un *bloque* es un conjunto de unidades experimentales homogéneas respecto de una fuente de variación ajena a los tratamientos. *Bloquear* es aplicar todos los tratamientos (o un subconjunto planeado de ellos) dentro de cada bloque y aleatorizar solo dentro del bloque.

Si el horno de convección y el túnel solo admiten cuatro charolas por día, cada día puede ser un bloque: en cada día se procesa una charola de cada método. Las diferencias entre días afectan por igual a los cuatro métodos y se pueden separar en el análisis.

La Figura 1.1 compara los dos planes. A la izquierda está la aleatorización que produce el código de la Sección 1.5.2, con las corridas repartidas en días en el orden en que salieron: cinco de los seis días se quedan sin algún método, y si un día fue más húmedo que los otros, esa humedad se carga a los métodos que tocaron ese día. A la derecha, cada día recibe los cuatro métodos y la aleatorización solo decide el orden dentro del día.

<figure class="figura">
<img src="../img/unidad1/croquis-bloqueo.svg" alt="Dos rejillas de seis columnas (días) por cuatro filas (charolas). En la izquierda, completamente al azar, los métodos caen sin orden y cinco días carecen de algún método: el día 1 no tiene infrarrojo, el 2 no tiene convección, el 3 y el 4 no tienen túnel y el 5 no tiene infrarrojo. En la derecha, en bloques, cada columna contiene una vez cada método: solar, convección, túnel e infrarrojo." width="760">
<figcaption><strong>Figura 1.1.</strong> Las 24 charolas del Ejemplo 1.1 en seis días de cuatro charolas. Izquierda: diseño completamente al azar (semilla 264, como en el código de la Sección 1.5.2). Derecha: cada día es un bloque con los cuatro métodos en orden aleatorio. Generada con <code>graficas/u1_croquis_bloqueo.py</code>.</figcaption>
</figure>

La ventaja del bloqueo se aprecia en el caso más simple, dos tratamientos y bloques de tamaño dos.

**Proposición 1.4.** Sean \\((Y\_{1j}, Y\_{2j})\\) las respuestas de los tratamientos 1 y 2 en el bloque \\(j\\), con \\(\text{Var}(Y\_{1j}) = \text{Var}(Y\_{2j}) = \sigma^2\\) y correlación \\(\rho > 0\\) inducida por el bloque. Entonces la diferencia \\(D\_j = Y\_{1j} - Y\_{2j}\\) cumple

\\[
\text{Var}(D\_j) = 2\sigma^2(1 - \rho),
\\]

menor que la varianza \\(2\sigma^2\\) de la diferencia entre dos unidades independientes.

*Demostración.* \\(\text{Var}(D\_j) = \text{Var}(Y\_{1j}) + \text{Var}(Y\_{2j}) - 2\\,\text{Cov}(Y\_{1j}, Y\_{2j}) = 2\sigma^2 - 2\rho\sigma^2\\). \\(\blacksquare\\)

Cuanto más homogéneas sean las unidades dentro del bloque (mayor \\(\rho\\)), mayor es la ganancia en precisión. La regla práctica, atribuida a Box, Hunter y Hunter, resume los tres principios: **bloquee lo que pueda y aleatorice lo que no pueda bloquear**. La Unidad 3 desarrolla los diseños de bloques.

> **Actividad 1.5.** (a) Calcule cuántas asignaciones distintas hay al repartir 12 macetas entre 3 fertilizantes con 4 macetas cada uno. (b) Modifique el código de esta sección para aleatorizar el Ejemplo 1.1 en seis días con cuatro charolas por día, de modo que cada día reciba los cuatro métodos en orden aleatorio.
