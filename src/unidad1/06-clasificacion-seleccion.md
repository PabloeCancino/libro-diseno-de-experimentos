# 1.6 Clasificación y selección de los diseños experimentales

## 1.6.1 Clasificación según el objetivo

Los diseños experimentales se agrupan de acuerdo con la pregunta que pretenden responder:

| Objetivo | Pregunta típica | Diseños |
|---|---|---|
| Comparar tratamientos | ¿Cuál de estos \\(k\\) tratamientos es mejor, o son iguales? | Completamente al azar, bloques completos al azar, cuadro latino, cuadro grecolatino |
| Estudiar el efecto de varios factores | ¿Qué factores influyen y cómo interactúan? | Factoriales completos \\(a \times b\\), \\(a \times b \times c\\), factorial general, \\(2^k\\) |
| Cribar muchos factores | ¿Cuáles de 6 u 8 factores candidatos importan? | Factoriales fraccionados \\(2^{k-p}\\), Plackett-Burman |
| Optimizar | ¿Qué niveles de los factores maximizan o minimizan la respuesta? | Superficies de respuesta (central compuesto, Box-Behnken) |
| Hacer robusto un producto o proceso | ¿Qué niveles hacen la respuesta insensible al ruido? | Diseño robusto (arreglos interno y externo) |
| Optimizar una mezcla | ¿Qué proporciones de los componentes conviene usar? | Diseños de mezclas |

Este curso cubre los dos primeros renglones (Unidades 2 a 4) e introduce el tercero (Unidad 5). Los tres últimos son materia de cursos posteriores.

## 1.6.2 Clasificación según las restricciones a la aleatorización

Una segunda clasificación atiende a cuántas fuentes de variación ajenas a los tratamientos se controlan mediante bloques:

- **Ninguna:** diseño completamente al azar (Unidad 2). Toda la aleatorización es libre.
- **Una:** diseño en bloques completos al azar (Sección 3.1). Se aleatoriza dentro de cada bloque.
- **Dos:** diseño en cuadro latino (Sección 3.2). Los tratamientos se acomodan en renglones y columnas.
- **Tres:** diseño en cuadro grecolatino (Sección 3.3). Las letras griegas pueden representar un tercer factor de bloque o, si interesa estudiarlo, un segundo factor de tratamiento.

## 1.6.3 Criterios de selección

La elección de un diseño depende de cinco preguntas:

1. **¿Cuál es el objetivo?** Comparar, caracterizar, cribar u optimizar.
2. **¿Cuántos factores se estudiarán?** Con uno basta un diseño de comparación; con dos o más conviene un factorial.
3. **¿Cuántos niveles tiene cada factor?** Para cribar se usan dos niveles; para detectar curvatura se requieren tres o más.
4. **¿Qué fuentes de ruido conocidas hay?** Cada una que pueda identificarse es candidata a bloque.
5. **¿Cuántas corridas permiten el tiempo y el presupuesto?** Esto limita el número de réplicas y puede obligar a fraccionar.

El diagrama de la Figura 1.1 resume la decisión para los diseños de este curso. Cada hoja lleva a la sección donde se estudia ese diseño.

<figure class="figura">

```mermaid
flowchart TD
  accTitle: Árbol de decisión para elegir un diseño experimental
  accDescr: Con un factor de interés, el número de fuentes de ruido a bloquear lleva a DCA, DBCA, cuadro latino o cuadro grecolatino. Con dos o más factores, el número de corridas posibles lleva a un factorial completo o a uno fraccionado.
  Q1{"¿Cuántos factores<br/>de interés?"}
  Q1 -->|Uno| Q2{"¿Fuentes de ruido<br/>a bloquear?"}
  Q1 -->|Dos o más| Q3{"¿Cuántas corridas<br/>posibles?"}
  Q2 -->|Ninguna| DCA["DCA<br/><small>Unidad 2</small>"]
  Q2 -->|Una| DBCA["DBCA<br/><small>Sección 3.1</small>"]
  Q2 -->|Dos| CL["Cuadro latino<br/><small>Sección 3.2</small>"]
  Q2 -->|Tres| CGL["Cuadro grecolatino<br/><small>Sección 3.3</small>"]
  Q3 -->|Suficientes| FC["Factorial completo<br/><small>Unidad 4 y Sección 5.1</small>"]
  Q3 -->|"Pocas, k grande"| FF["Factorial fraccionado<br/><small>Sección 5.2</small>"]
  click DCA "../unidad2/01-dca-anova.html" "Ir a la Unidad 2"
  click DBCA "../unidad3/01-bloques-completos-azar.html" "Ir a la Sección 3.1"
  click CL "../unidad3/02-cuadro-latino.html" "Ir a la Sección 3.2"
  click CGL "../unidad3/03-cuadro-grecolatino.html" "Ir a la Sección 3.3"
  click FC "../unidad4/01-conceptos-basicos.html" "Ir a la Unidad 4"
  click FF "../unidad5/02-factorial-fraccionado.html" "Ir a la Sección 5.2"
```

<figcaption><strong>Figura 1.1.</strong> Elección del diseño según el número de factores de interés, las fuentes de ruido que se bloquean y las corridas disponibles. DCA: diseño completamente al azar; DBCA: diseño en bloques completos al azar. Cada hoja es un enlace a la sección correspondiente.</figcaption>
</figure>

> **Actividad 1.6.** Dibuje en su cuaderno una versión ampliada del diagrama anterior que incluya los diseños de superficie de respuesta y de mezclas. Para cada hoja del diagrama escriba un ejemplo de su área de interés.
