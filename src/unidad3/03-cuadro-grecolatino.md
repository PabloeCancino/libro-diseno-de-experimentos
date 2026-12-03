# 3.3 Diseño en cuadro grecolatino

## 3.3.1 Cuadrados latinos ortogonales

**Definición 3.6 (Ortogonalidad).** Dos cuadrados latinos del mismo orden son *ortogonales* si, al superponerlos, cada uno de los \\(p^2\\) pares ordenados (letra latina, letra griega) aparece exactamente una vez.

**Definición 3.7 (Cuadro grecolatino).** Un *cuadro grecolatino de orden \\(p\\)* es la superposición de dos cuadrados latinos ortogonales de orden \\(p\\), uno con letras latinas y otro con letras griegas.

Ejemplo de orden 4, superponiendo el cuadrado de la Sección 3.2.1 con uno ortogonal:

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | Aα | Bβ | Cγ | Dδ |
| 2 | Bγ | Aδ | Dα | Cβ |
| 3 | Cδ | Dγ | Aβ | Bα |
| 4 | Dβ | Cα | Bδ | Aγ |

Se puede verificar que cada letra griega aparece una vez por renglón y por columna, y que cada par latino-griego aparece una sola vez.

**Existencia.** Euler conjeturó en 1782 que no existen cuadros grecolatinos de orden \\(p \equiv 2 \pmod 4\\). Para \\(p = 2\\) es inmediato y para \\(p = 6\\) lo demostró Tarry en 1900 revisando todos los casos. En 1959 Bose, Shrikhande y Parker probaron que la conjetura es falsa para todo \\(p \ge 10\\): existen cuadros grecolatinos de todos los órdenes excepto 2 y 6. Para \\(p\\) primo o potencia de un primo se construyen fácilmente con aritmética de campos finitos (Ejercicio 10).

## 3.3.2 El diseño

En el diseño en cuadro grecolatino los renglones, las columnas y las letras griegas representan **tres factores de bloque**, y las letras latinas los tratamientos. Con \\(p^2\\) corridas se controlan tres fuentes de variación ajenas a los tratamientos. Las letras griegas también pueden representar un segundo factor de tratamiento, siempre que se acepte el supuesto de que no interactúa con el primero.

El modelo agrega un término al del cuadro latino:

\\[
Y\_{ijlm} = \mu + \alpha\_i + \gamma\_j + \tau\_l + \omega\_m + \varepsilon\_{ijlm},
\\]

donde \\(\omega\_m\\) es el efecto de la letra griega \\(m\\). La suma de cuadrados de las letras griegas se calcula igual que las demás, \\(SC\_{Gr} = \frac{1}{p}\sum\_m Y\_m^2 - Y^2/p^2\\), y el error queda con \\((p-1)(p-3)\\) grados de libertad.

| Fuente | gl |
|---|---|
| Tratamientos (latinas) | \\(p - 1\\) |
| Renglones | \\(p - 1\\) |
| Columnas | \\(p - 1\\) |
| Letras griegas | \\(p - 1\\) |
| Error | \\((p-1)(p-3)\\) |
| Total | \\(p^2 - 1\\) |

Con \\(p = 4\\) el error tiene solo 3 grados de libertad, y con \\(p = 3\\) ninguno. El cuadro grecolatino es útil sobre todo para \\(p \ge 5\\), o replicado.

## 3.3.3 Ejemplo

**Ejemplo 3.3.** En el experimento del Ejemplo 3.2 la fruta de cada charola provino de uno de cuatro lotes, asignados según las letras griegas del cuadro anterior (columna `lote` de `datos/u3_mango_cuadro.csv`). Los totales por lote son α 32.0, β 30.6, γ 31.2, δ 29.6, de donde

\\[
SC\_{Gr} = \frac{32.0^2 + 30.6^2 + 31.2^2 + 29.6^2}{4} - 951.7225 = 0.7675.
\\]

Las demás sumas de cuadrados no cambian, gracias a la ortogonalidad; la de los lotes sale del error:

| Fuente | SC | gl | CM | \\(F\_0\\) |
|---|---|---|---|---|
| Método | 23.728 | 3 | 7.909 | 351.5 |
| Día | 4.248 | 3 | 1.416 | |
| Técnico | 2.168 | 3 | 0.723 | |
| Lote | 0.768 | 3 | 0.256 | |
| Error | 0.068 | 3 | 0.0225 | |
| Total | 30.978 | 15 | | |

El cuadrado medio del error baja de 0.139 a 0.0225, pero con solo 3 grados de libertad el valor crítico \\(F\_{0.05,\\,3,\\,3} = 9.28\\) es alto. La ganancia en precisión se paga en grados de libertad, y el investigador debe decidir antes del experimento si la tercera fuente de variación es lo bastante importante como para justificar el costo.

> **Actividad 3.3.** Verifique que los dos cuadrados latinos que forman el cuadro grecolatino de esta sección son ortogonales escribiendo la lista de los 16 pares.
