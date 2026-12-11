# 5.2 Diseños factoriales fraccionados \\(2^{k-p}\\)

## 5.2.1 Motivación

Un factorial \\(2^6\\) requiere 64 corridas y estima 63 efectos, de los cuales 42 son interacciones de tres o más factores que casi nunca interesan. Si se acepta el principio de esparcimiento de efectos, buena parte de esas corridas se gasta en estimar con precisión cantidades que se presumen nulas. Un **diseño fraccionado** corre solo una fracción \\(1/2^p\\) de los tratamientos, elegida de modo que los efectos de interés queden confundidos solo con efectos que se suponen despreciables. Cuánto se puede separar depende de la **resolución** del diseño (Sección 5.2.3): en los de resolución V los efectos principales y las interacciones dobles quedan libres entre sí; en los de resolución IV los efectos principales quedan libres, pero las interacciones dobles se confunden unas con otras y solo se estiman sus sumas; en los de resolución III, los efectos principales se confunden con interacciones dobles.

## 5.2.2 La fracción un medio

Para cuatro factores, una fracción un medio del \\(2^4\\) tiene 8 corridas. Se construye escribiendo el factorial \\(2^3\\) completo en \\(A\\), \\(B\\) y \\(C\\), y definiendo el cuarto factor con la columna de la interacción triple:

\\[
D = ABC.
\\]

A esta igualdad se le llama **generador** de la fracción. Multiplicando ambos lados por \\(D\\), y como \\(D^2 = I\\) (la columna de unos), se obtiene la **relación definidora**

\\[
I = ABCD.
\\]

La palabra \\(ABCD\\) indica que, en las 8 corridas elegidas, el producto de los signos de los cuatro factores es siempre \\(+1\\).

**Proposición 5.2.** En una fracción con relación definidora \\(I = W\\), la columna de signos de un efecto \\(X\\) coincide con la del efecto \\(XW\\), donde el producto se calcula eliminando las letras que aparecen dos veces. En consecuencia, el contraste de \\(X\\) estima la suma \\(X + XW\\).

*Demostración.* En las corridas de la fracción, la columna de \\(W\\) es la columna de unos. La columna de \\(XW\\) es el producto elemento por elemento de las columnas de \\(X\\) y de \\(W\\), es decir, la columna de \\(X\\) multiplicada por unos. Las letras repetidas se eliminan porque el cuadrado de una columna de signos es la columna de unos. Como las dos columnas son idénticas, el contraste calculado con ellas es el mismo, y su esperanza es la suma de los dos efectos. \\(\blacksquare\\)

Se dice que \\(X\\) y \\(XW\\) son **alias**. Para \\(I = ABCD\\):

\\[
A = BCD, \quad B = ACD, \quad C = ABD, \quad D = ABC, \quad AB = CD, \quad AC = BD, \quad AD = BC.
\\]

Los efectos principales quedan confundidos solo con interacciones triples, que se suponen despreciables; las interacciones dobles quedan confundidas entre sí, por parejas.

**Ejemplo 5.2.** Suponga que en el Ejemplo 5.1 se hubieran corrido solo los 8 tratamientos con \\(ABCD = +1\\): \\((1)\\), \\(ab\\), \\(ac\\), \\(bc\\), \\(ad\\), \\(bd\\), \\(cd\\) y \\(abcd\\), con tiempos 8.5, 5.4, 7.9, 10.0, 6.8, 7.4, 11.0 y 6.9 h. Cada efecto se estima ahora con divisor 4:

| Cadena de alias | Estimación | Factorial completo |
|---|---|---|
| \\(A + BCD\\) | −2.475 | \\(A = -2.475\\) |
| \\(B + ACD\\) | −1.125 | \\(B = -1.125\\) |
| \\(C + ABD\\) | 1.925 | \\(C = 1.900\\) |
| \\(D + ABC\\) | 0.075 | \\(D = -0.025\\) |
| \\(AB + CD\\) | −0.075 | \\(AB = 0.000\\), \\(CD = -0.075\\) |
| \\(AC + BD\\) | −0.625 | \\(AC = -0.725\\), \\(BD = 0.100\\) |
| \\(AD + BC\\) | 0.125 | \\(AD = 0.050\\), \\(BC = 0.075\\) |

Con la mitad de las corridas se identifican los mismos factores activos. La cadena \\(AC + BD\\) es grande, y los datos de la fracción no pueden decir cuál de las dos interacciones es la responsable. El **principio de herencia** lo resuelve: una interacción suele ser activa cuando lo son sus factores, y como \\(A\\) y \\(C\\) son activos y \\(D\\) no lo es, la interpretación natural es \\(AC\\). Si la duda importara, se correría la otra mitad, como se explica en la Sección 5.2.5.

La Figura 5.3 muestra qué corridas se eligieron. En cada uno de los dos cubos quedan cuatro vértices, ninguno vecino de otro, de modo que cada arista del cubo tiene exactamente un vértice de la fracción. Por eso cada factor aparece cuatro veces en su nivel alto y cuatro en su nivel bajo, y los efectos principales se siguen estimando con columnas balanceadas.

<figure class="figura">
<img src="../img/unidad5/fraccion-2k1-secado.svg" alt="Dos cubos con los factores A, B y C, uno sin pretratamiento y otro con ácido cítrico. En el primero están marcados los vértices (1) con 8.5 h, ab con 5.4, ac con 7.9 y bc con 10.0; en el segundo, ad con 6.8, bd con 7.4, cd con 11.0 y abcd con 6.9. Los otros ocho vértices quedan huecos." width="760">
<figcaption><strong>Figura 5.3.</strong> La fracción un medio \(I = ABCD\) del Ejemplo 5.2 dentro del factorial \(2^4\) del Ejemplo 5.1. Los vértices llenos son las ocho corridas de la fracción, con su tiempo de secado (h). Generada con <code>graficas/u5_fraccion_2k1.py</code>.</figcaption>
</figure>

## 5.2.3 Fracciones más pequeñas y resolución

Una fracción \\(1/2^p\\) de un \\(2^k\\), que se denota \\(2^{k-p}\\), se construye escribiendo un factorial completo en \\(k - p\\) factores y definiendo los \\(p\\) restantes con \\(p\\) generadores independientes. La relación definidora contiene los \\(p\\) generadores y todos sus productos: \\(2^p - 1\\) palabras en total. Cada efecto tiene \\(2^p - 1\\) alias.

**Ejemplo 5.3.** Para estudiar seis factores en 16 corridas, una fracción \\(2^{6-2}\\), se escribe el \\(2^4\\) en \\(A\\), \\(B\\), \\(C\\), \\(D\\) y se definen \\(E = ABC\\) y \\(F = BCD\\). Las palabras generadoras son \\(ABCE\\) y \\(BCDF\\), y su producto es \\(ABCE \cdot BCDF = ADEF\\). La relación definidora es

\\[
I = ABCE = BCDF = ADEF.
\\]

Multiplicando cada efecto por las tres palabras se obtienen sus alias. Los efectos principales solo se confunden con interacciones de tres factores o más (por ejemplo, \\(A = BCE = DEF = ABCDF\\)), y las interacciones dobles se confunden entre sí en siete cadenas:

\\[
AB = CE, \quad AC = BE, \quad AD = EF, \quad AE = BC = DF, \quad AF = DE, \quad BD = CF, \quad BF = CD.
\\]

**Definición 5.1 (Resolución).** La **resolución** de un diseño fraccionado es la longitud de la palabra más corta de su relación definidora. Se escribe con números romanos como subíndice, por ejemplo \\(2^{6-2}\_{IV}\\).

**Proposición 5.3.** En un diseño de resolución \\(R\\), ningún efecto de orden \\(s\\) es alias de un efecto de orden menor que \\(R - s\\).

*Demostración.* Si \\(X\\) (de \\(s\\) letras) y \\(Y\\) son alias, entonces \\(XY\\) es una palabra \\(W\\) de la relación definidora, y \\(Y = XW\\). Como \\(W\\) tiene al menos \\(R\\) letras y al multiplicar por \\(X\\) se eliminan a lo más \\(s\\) de ellas, \\(Y\\) conserva al menos \\(R - s\\) letras de \\(W\\). \\(\blacksquare\\)

De ahí la lectura práctica de las resoluciones más usadas:

- **Resolución III.** Los efectos principales no se confunden entre sí, pero sí con interacciones dobles. Sirven para cribar muchos factores cuando se está dispuesto a suponer que las interacciones son despreciables.
- **Resolución IV.** Los efectos principales no se confunden con interacciones dobles, pero las interacciones dobles se confunden entre sí. Las fracciones de los Ejemplos 5.2 y 5.3 son de resolución IV.
- **Resolución V.** Los efectos principales y las interacciones dobles no se confunden entre sí; cada interacción doble es alias de interacciones de orden tres o mayor.

## 5.2.4 Elección de generadores

Para un mismo \\(k\\) y \\(p\\) hay muchas elecciones de generadores. Se prefiere la de **máxima resolución** y, entre las de igual resolución, la de **mínima aberración**, que tiene el menor número de palabras de longitud mínima y, por lo tanto, la menor cantidad de interacciones dobles confundidas. La tabla siguiente reúne diseños de uso frecuente:

| Factores | Corridas | Diseño | Generadores |
|---|---|---|---|
| 3 | 4 | \\(2^{3-1}\_{III}\\) | \\(C = AB\\) |
| 4 | 8 | \\(2^{4-1}\_{IV}\\) | \\(D = ABC\\) |
| 5 | 8 | \\(2^{5-2}\_{III}\\) | \\(D = AB\\), \\(E = AC\\) |
| 5 | 16 | \\(2^{5-1}\_{V}\\) | \\(E = ABCD\\) |
| 6 | 8 | \\(2^{6-3}\_{III}\\) | \\(D = AB\\), \\(E = AC\\), \\(F = BC\\) |
| 6 | 16 | \\(2^{6-2}\_{IV}\\) | \\(E = ABC\\), \\(F = BCD\\) |
| 7 | 8 | \\(2^{7-4}\_{III}\\) | \\(D = AB\\), \\(E = AC\\), \\(F = BC\\), \\(G = ABC\\) |
| 7 | 16 | \\(2^{7-3}\_{IV}\\) | \\(E = ABC\\), \\(F = BCD\\), \\(G = ACD\\) |

El \\(2^{7-4}\_{III}\\) estudia siete factores en ocho corridas; es un diseño **saturado**, porque usa todos los grados de libertad disponibles para efectos principales.

## 5.2.5 Experimentación secuencial y fracciones complementarias

Los diseños fraccionados se usan como primer paso de una secuencia. Si la fracción deja ambigüedades, se agregan corridas para resolverlas, en lugar de empezar de nuevo.

**Fracción complementaria.** Las dos fracciones un medio con \\(I = +ABCD\\) e \\(I = -ABCD\\) forman juntas el factorial completo. Si se corre la segunda después de la primera, al combinar los contrastes se separan los alias: la semisuma de las estimaciones de las dos fracciones da \\(AC\\) y la semidiferencia da \\(BD\\).

**Reflexión completa** (*foldover*). Si a una fracción de resolución III se le agrega la fracción con todos los signos invertidos, el diseño combinado tiene resolución IV: los efectos principales quedan libres de interacciones dobles. Invirtiendo los signos de un solo factor, se libera ese factor y todas sus interacciones dobles.

Cuando se agrega una segunda fracción en otro momento, conviene tratar cada fracción como un bloque, porque las condiciones pudieron cambiar entre una y otra. El efecto de bloque se confunde entonces con la palabra que distingue las fracciones (en el ejemplo, \\(ABCD\\)), que es una interacción de orden alto.

> **Actividad 5.2.** Construya la fracción \\(2^{5-2}\_{III}\\) con \\(D = AB\\) y \\(E = AC\\). Escriba su relación definidora completa y los alias de los cinco efectos principales. ¿Cuántas interacciones dobles se confunden con \\(A\\)?
