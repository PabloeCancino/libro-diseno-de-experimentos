# 3.2 Diseño en cuadro latino

## 3.2.1 Dos fuentes de variación

Supongamos que el laboratorio solo puede procesar cuatro charolas por día y que cuatro técnicos distintos preparan y cargan el equipo. Tanto el día (temperatura y humedad ambiente) como el técnico pueden influir en la respuesta. Un DBCA con los días como bloques controlaría solo una de las dos fuentes. El cuadro latino controla ambas a la vez con el mismo número de corridas.

**Definición 3.3 (Cuadrado latino).** Un *cuadrado latino de orden \\(p\\)* es un arreglo de \\(p \times p\\) celdas, cada una ocupada por uno de \\(p\\) símbolos, de modo que cada símbolo aparece exactamente una vez en cada renglón y exactamente una vez en cada columna.

**Definición 3.4 (Diseño en cuadro latino).** En un *diseño en cuadro latino* los renglones corresponden a los niveles de un primer factor de bloque, las columnas a los de un segundo factor de bloque y las letras a los \\(p\\) tratamientos. Requiere que los dos factores de bloque y el factor de tratamientos tengan el mismo número \\(p\\) de niveles, y usa \\(N = p^2\\) corridas.

Un cuadrado latino de orden 4:

| | Técnico 1 | Técnico 2 | Técnico 3 | Técnico 4 |
|---|---|---|---|---|
| Día 1 | A | B | C | D |
| Día 2 | B | A | D | C |
| Día 3 | C | D | A | B |
| Día 4 | D | C | B | A |

Cada método (A = solar, B = convección, C = túnel, D = infrarrojo) se procesa una vez cada día y una vez con cada técnico.

## 3.2.2 Aleatorización

Para orden 4 existen 576 cuadrados latinos distintos. La aleatorización consiste en elegir uno al azar. En la práctica se elige al azar uno de los cuadrados **estándar** (con la primera fila y la primera columna en orden alfabético; hay cuatro de orden 4, Ejercicio 6), se permutan al azar sus renglones y luego sus columnas, y se asignan al azar los tratamientos a las letras. Todo cuadrado latino se obtiene de algún cuadrado estándar permutando renglones y columnas, de modo que así cualquiera de los 576 puede resultar elegido. Si se parte siempre del mismo cuadrado estándar, solo se alcanza una parte de ellos.

## 3.2.3 Modelo y análisis

**Definición 3.5 (Modelo del cuadro latino).** Si la letra que ocupa la celda \\((i, j)\\) es el tratamiento \\(l\\),

\\[
Y\_{ijl} = \mu + \alpha\_i + \gamma\_j + \tau\_l + \varepsilon\_{ijl}, \qquad i, j, l = 1, \dots, p,
\\]

donde \\(\alpha\_i\\) es el efecto del renglón \\(i\\), \\(\gamma\_j\\) el de la columna \\(j\\) y \\(\tau\_l\\) el del tratamiento \\(l\\), cada conjunto con suma cero, y los errores son independientes \\(\mathcal{N}(0, \sigma^2)\\). Solo se observan \\(p^2\\) de las \\(p^3\\) combinaciones \\((i, j, l)\\).

La descomposición es análoga a la del DBCA, con un término más:

\\[
SC\_T = SC\_{Trat} + SC\_{Ren} + SC\_{Col} + SC\_E,
\\]

\\[
SC\_{Trat} = \frac{1}{p}\sum\_{l} Y\_{\cdot\cdot l}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{p^2}, \quad
SC\_{Ren} = \frac{1}{p}\sum\_{i} Y\_{i\cdot\cdot}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{p^2}, \quad
SC\_{Col} = \frac{1}{p}\sum\_{j} Y\_{\cdot j\cdot}^2 - \frac{Y\_{\cdot\cdot\cdot}^2}{p^2}.
\\]

La descomposición es ortogonal porque cada tratamiento aparece una vez en cada renglón y en cada columna: al sumar los efectos de los tratamientos dentro de cualquier renglón se obtiene \\(\sum\_l \tau\_l = 0\\).

| Fuente | SC | gl | CM | \\(F\_0\\) |
|---|---|---|---|---|
| Tratamientos | \\(SC\_{Trat}\\) | \\(p - 1\\) | \\(CM\_{Trat}\\) | \\(CM\_{Trat}/CM\_E\\) |
| Renglones | \\(SC\_{Ren}\\) | \\(p - 1\\) | \\(CM\_{Ren}\\) | |
| Columnas | \\(SC\_{Col}\\) | \\(p - 1\\) | \\(CM\_{Col}\\) | |
| Error | \\(SC\_E\\) | \\((p-2)(p-1)\\) | \\(CM\_E\\) | |
| Total | \\(SC\_T\\) | \\(p^2 - 1\\) | | |

Los grados de libertad del error, \\((p-2)(p-1)\\), son pocos cuando \\(p\\) es pequeño: 2 para \\(p = 3\\) y 6 para \\(p = 4\\). Por eso, con \\(p \le 4\\) conviene **replicar** el cuadrado, es decir, usar dos o más cuadrados latinos, lo que se estudia en los ejercicios.

## 3.2.4 Ejemplo

**Ejemplo 3.2 (Tiempo de secado).** Se mide el tiempo (h) que tarda cada charola en alcanzar 12 % de humedad, con los métodos asignados según el cuadrado de la Sección 3.2.1 (`datos/u3_mango_cuadro.csv`):

| | Técnico 1 | Técnico 2 | Técnico 3 | Técnico 4 | \\(Y\_{i\cdot\cdot}\\) |
|---|---|---|---|---|---|
| Día 1 | A 10.4 | B 7.6 | C 7.8 | D 6.5 | 32.3 |
| Día 2 | B 7.7 | A 8.3 | D 6.2 | C 7.5 | 29.7 |
| Día 3 | C 7.9 | D 6.3 | A 10.0 | B 9.1 | 33.3 |
| Día 4 | D 5.5 | C 6.3 | B 6.9 | A 9.4 | 28.1 |
| \\(Y\_{\cdot j\cdot}\\) | 31.5 | 28.5 | 30.9 | 32.5 | 123.4 |

Totales por método: A (solar) 38.1, B (convección) 31.3, C (túnel) 29.5, D (infrarrojo) 24.5. Con \\(\sum Y^2 = 982.70\\) y \\(Y\_{\cdot\cdot\cdot}^2/16 = 951.7225\\):

| Fuente | SC | gl | CM | \\(F\_0\\) | Valor \\(p\\) |
|---|---|---|---|---|---|
| Método | 23.728 | 3 | 7.909 | 56.83 | 0.0001 |
| Día | 4.248 | 3 | 1.416 | 10.17 | |
| Técnico | 2.168 | 3 | 0.723 | 5.19 | |
| Error | 0.835 | 6 | 0.139 | | |
| Total | 30.978 | 15 | | | |

Con \\(F\_{0.05,\\,3,\\,6} = 4.76\\) se rechaza \\(H\_0\\). Para Tukey, \\(q\_{0.05}(4, 6) = 4.896\\) y \\(\text{HSD} = 4.896\sqrt{0.139/4} = 0.913\\) h. Las medias son 9.53 (solar), 7.83 (convección), 7.38 (túnel) y 6.13 (infrarrojo); solo convección y túnel no difieren. El infrarrojo, que deja menos humedad residual, también es el más rápido.

> **Actividad 3.2.** Escriba un cuadrado latino estándar de orden 5 y aleatorícelo siguiendo la Sección 3.2.2. Verifique que el resultado sigue siendo un cuadrado latino.
