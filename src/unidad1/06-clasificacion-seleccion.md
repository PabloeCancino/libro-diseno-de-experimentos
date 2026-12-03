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

El siguiente diagrama resume la decisión para los diseños de este curso.

```text
                       ¿Cuántos factores de interés?
                      /                              \
                  Uno                              Dos o más
                   |                                    |
     ¿Fuentes de ruido a bloquear?             ¿Cuántas corridas posibles?
     /        |          |        \              /                  \
 Ninguna     Una        Dos       Tres     Suficientes          Pocas, k grande
    |         |          |          |           |                      |
   DCA       DBCA    Cuadro     Cuadro     Factorial            Factorial
                     latino   grecolatino  completo            fraccionado
```

DCA: diseño completamente al azar; DBCA: diseño en bloques completos al azar.

> **Actividad 1.6.** Dibuje en su cuaderno una versión ampliada del diagrama anterior que incluya los diseños de superficie de respuesta y de mezclas. Para cada hoja del diagrama escriba un ejemplo de su área de interés.
