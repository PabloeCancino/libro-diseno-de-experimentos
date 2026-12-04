# Diseño de Experimentos — Libro de acompañamiento para la Licenciatura en Matemáticas

**Autor:** Dr. Pablo Eduardo Cancino Marentes  
**Institución:** Universidad Autónoma de Nayarit, Unidad Académica de Ciencias Básicas e Ingenierías, Programa Académico de Licenciatura en Matemáticas (PALMAT).  

Este repositorio contiene el texto, en formato [mdBook](https://rust-lang.github.io/mdBook/), del libro de acompañamiento (estudio y actividades) de la unidad de aprendizaje *Diseño de Experimentos* (clave CBIMAT-264) de la Licenciatura en Matemáticas de la UAN. Cubre las cuatro unidades del programa oficial (introducción al diseño de experimentos, experimentos con un solo factor, diseños de bloques y diseños factoriales) y una unidad complementaria de diseños factoriales \(2^k\) y fraccionados, con laboratorios en Python, ejercicios por unidad, auto-examen semestral y banco de reactivos resueltos.

## Libro en formato mdBook

Disponible para lectura en línea en:  
👉 **[https://pabloecancino.github.io/libro-diseno-de-experimentos/](https://pabloecancino.github.io/libro-diseno-de-experimentos/)**

## Estructura del libro

- **Unidad 1.** Introducción al diseño de experimentos (definiciones básicas, etapas, consideraciones prácticas, principios de aleatorización, replicación y bloqueo, clasificación y selección de diseños).
- **Unidad 2.** Experimentos con un solo factor (diseño completamente al azar y ANOVA, comparaciones múltiples, verificación de supuestos y transformaciones, tamaño de muestra, el ANOVA como modelo lineal y teorema de Cochran, efectos aleatorios con un factor, laboratorio en Python).
- **Unidad 3.** Diseños de bloques (bloques completos al azar, cuadro latino, cuadro grecolatino, laboratorio en Python).
- **Unidad 4.** Diseños factoriales (factorial frente a un factor a la vez, dos y tres factores, factorial general, modelos aleatorios y mixtos, laboratorio en Python).
- **Unidad 5 (complementaria).** Diseños factoriales \(2^k\), fraccionados \(2^{k-p}\) e introducción a la superficie de respuesta.
- **Evaluación y apéndices.** Proyecto integrador, auto-examen semestral, tablas estadísticas, guía rápida de Python, banco de reactivos resueltos, bibliografía comentada y un apéndice opcional de MANOVA con ejemplos en Python y R.

## Estructura del repositorio

```
src/          Capítulos del libro (Markdown + MathJax)
datos/        Conjuntos de datos CSV de ejemplos, laboratorios y ejercicios
codigo/       Dependencias de Python de los laboratorios
tools/        Scripts de mantenimiento del formato matemático
```

## Cómo compilar el libro localmente

```bash
# Instalar mdBook (requiere Rust/Cargo: https://rustup.rs)
cargo install mdbook

git clone https://github.com/PabloeCancino/libro-diseno-de-experimentos.git
cd libro-diseno-de-experimentos

mdbook serve --open
```

El HTML compilado se genera en la carpeta `book/` (excluida del control de versiones).

Para ejecutar los laboratorios:

```bash
python -m pip install -r codigo/requirements.txt
```

## Publicación automática en GitHub Pages

El flujo `.github/workflows/deploy.yml` reconstruye y publica el libro en GitHub Pages con cada `push` a la rama `main`. Para activarlo:

1. En GitHub, ir a **Settings → Pages**.
2. En "Build and deployment", seleccionar **Source: GitHub Actions**.

## Licencia

[CC BY-NC-ND 4.0](LICENSE.md) © 2026 Dr. Pablo Eduardo Cancino Marentes.
