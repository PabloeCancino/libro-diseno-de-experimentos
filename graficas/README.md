# Figuras del libro

Cada script de esta carpeta produce una figura a partir de los datos de `datos/` y la guarda como SVG en `src/img/unidadN/`. Las figuras generadas se suben al repositorio junto con su script, así que la publicación en GitHub Pages no necesita Python; el script sirve para volver a generar la figura cuando cambien los datos o el texto.

## Volver a generar

Desde la raíz del repositorio, con las bibliotecas de `codigo/requirements.txt` instaladas:

```bash
cd graficas
python u2_anova_descomposicion.py     # o cualquier otro script
```

Para regenerar todas:

```bash
cd graficas
for f in u*.py; do python "$f"; done
```

| Script | Figura | Sección | Datos |
|---|---|---|---|
| `u1_croquis_bloqueo.py` | Figura 1.1 | 1.5.3 | (aleatorización con semilla 264) |
| `u2_anova_descomposicion.py` | Figura 2.1 | 2.1.6 | `u2_deshidratado_mango.csv` |
| `u2_tukey.py` | Figura 2.2 | 2.2.6 | `u2_deshidratado_mango.csv` |
| `u2_residuos_supuestos.py` | Figura 2.3 | 2.3.4 | `u2_deshidratado_mango.csv` |
| `u2_residuos_mohos.py` | Figura 2.4 | 2.3.8 | `u2_mohos_empaque.csv` |
| `u2_potencia.py` | Figura 2.5 | 2.4.4 | (parámetros del Ejemplo 2.3) |
| `u2_proyeccion.py` | Figura 2.6 | 2.5.5 | (vector del Ejemplo 2.4) |
| `u3_bloqueo_residuos.py` | Figura 3.1 | 3.1.5 | `u3_mango_lotes.csv` |
| `u4_interaccion_vitc.py` | Figura 4.1 | 4.1.4 | `u4_vitc_temp_grosor.csv` |
| `u5_seminormal_lenth.py` | Figura 5.1 | 5.1.4 | `u5_secado_2k.csv` |
| `u5_cubo_2k.py` | Figura 5.2 | 5.1.5 | `u5_secado_2k.csv` |
| `u5_fraccion_2k1.py` | Figura 5.3 | 5.2.2 | `u5_secado_2k.csv` |
| `u5_superficie_ccd.py` | Figura 5.4 | 5.3.5 | `u5_ccd_aceptacion.csv` |

La Figura 1.2 (árbol de decisión de la Sección 1.6.3) no tiene script: está escrita en Mermaid dentro del propio Markdown.

## Convenciones

- `estilo.py` fija la tipografía, los colores y el formato de salida. Todas las figuras lo importan.
- Las figuras se guardan con fondo blanco (una imagen externa no hereda los colores del tema) y con el texto como texto (`svg.fonttype = "none"`).
- En el Markdown cada figura va dentro de `<figure class="figura">` con su `<figcaption>` numerado por unidad (Figura 4.1, 4.2…), texto alternativo que describe lo que muestra y una referencia desde el párrafo que la usa.
- Las figuras no resuelven las actividades del libro. Si una actividad pide construir una gráfica, se elige otra figura para esa sección (por ejemplo, la 2.2 y la 3.1).
- No se usa notación de MathText (`$\bar{Y}$`) en las etiquetas: con el texto conservado como texto, algunos navegadores no la dibujan bien. Se escriben los símbolos con caracteres Unicode (Ȳ, ŷ, λ₂).

## Diagramas Mermaid

Basta escribir un bloque de código marcado `mermaid` en el Markdown. El script `theme/mermaid-init.js` (declarado en `book.toml`) lo detecta y carga `src/js/mermaid.min.js` solo en las páginas que tienen diagramas. No se usa el preprocesador `mdbook-mermaid`, de modo que la acción de publicación no depende de su compatibilidad con la versión más reciente de mdBook. La biblioteca es Mermaid 11.17.2 (licencia MIT, en `src/js/mermaid.LICENSE`).
