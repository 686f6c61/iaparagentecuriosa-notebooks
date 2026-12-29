# Vistas previas del catálogo

> Las tarjetas son una selección de evidencia de referencia, no un registro de todas las figuras de cada Run All. La revisión sin instalación añade láminas y talleres visuales a los cuadernos; las imágenes de esta galería conservan las fuentes originales del kit y las capturas históricas legadas.

Cada cuaderno del README tiene una imagen enlazada a su versión completa. No necesitas
ejecutar nada para ver qué evidencia encontrarás, y el enlace de Colab de la lista
sigue abriendo el cuaderno correspondiente.

- **Edición 1.1 (F01–F12 más el cuaderno cero):** 35 vistas históricas de la portada
  de Jupyter y las figuras que producía el cuaderno. Cuando el cuaderno no dibuja gráficos,
  se conserva su portada; no se le ha añadido una falsa salida. Se mantienen los WebP originales.
- **Kits autónomos:** 141 tarjetas, una por cuaderno de F13–F20. 127 utilizan un SVG original,
  una monta tres imágenes PNG originales y 13 dibujan métricas de referencia del ZIP.
  La tarjeta identifica claramente estas últimas como «Gráfico derivado de métricas archivadas».
  No son capturas simuladas de Colab ni prometen que una ejecución distinta dé los mismos resultados.
  Algunas fuentes incluyen un control negativo o un resultado que no pasa una puerta de calidad:
  se conserva la evidencia, no se elige solo lo que sale bien.

Las tarjetas muestran el título de la portada, número de fascículo y capítulo, figura real,
atribución y procedencia. No contienen nombres ni correos privados. La figura se escala
proporcionalmente sin recortarla; las imágenes de píxeles de procedencia se amplían con vecino
más próximo para no interpolar píxeles inexistentes. Las barras derivadas comienzan en cero,
usan las mismas unidades dentro de cada gráfico y muestran los valores redondeados únicamente
para lectura. El JSON y la receta conservan los números y campos originales.

## Cómo regenerar sin acceso a APIs ni a los datos externos

Para las tarjetas autónomas basta Python 3.12+, Pillow, librsvg y DejaVu Sans. No se
ejecuta el código del cuaderno, no se extrae su ZIP al disco y no se hace ninguna descarga
durante la generación. El ZIP exacto y los datos de referencia están incorporados en el cuaderno.

En Linux (Debian/Ubuntu):

```bash
sudo apt install librsvg2-bin fonts-dejavu-core
python -m pip install Pillow
```

En macOS, con Homebrew:

```bash
brew install librsvg
brew install --cask font-dejavu
python -m pip install Pillow
export PREVIEW_FONT_DIR="$HOME/Library/Fonts"  # si DejaVu Sans está aquí
```

También se puede usar DejaVu Sans de una instalación existente de Matplotlib.
Si instalas la fuente en otra carpeta, indica su ruta con `PREVIEW_FONT_DIR`.

```bash
python scripts/generar_previsualizaciones.py
python scripts/generar_readme.py
python scripts/comprobar.py
```

Para cambiar una única tarjeta:

```bash
python scripts/generar_previsualizaciones.py --solo   "Facsímil 19/22-laboratorio-integrador.ipynb"
python scripts/generar_readme.py
```

El generador produce `docs/img/autonomos/fNN/<nombre>.webp` (1440 × 1100) y
`docs/img/autonomos/fNN/min/<nombre>.webp` (580 × 443). No usa solo el basename:
por ejemplo, los integradores de F17 y F18 comparten nombre, no imagen.
El README carga las miniaturas; al pulsarlas se abren las completas.
La edición 1.1 conserva su flujo independiente de `generar_imagenes.py`.

## Procedencia, cambios y revisiones

- [Manifiesto de vistas](../scripts/previsualizaciones-manifest.json): cada ruta de
  cuaderno enlaza SHA-256 del notebook y ZIP, nombre y SHA-256 de los archivos fuente
  exactos, receta y descripción, ruta, SHA-256 y bytes de ambos WebP.
- [Recetas](../scripts/previsualizaciones-recetas.json): selección editorial de la
  figura dentro de cada ZIP cuando hay varias, composición de los PNG de F15.18
  y campos JSON exactos para las gráficas derivadas. Si un nuevo cuaderno tiene una
  figura SVG directa en `output/`, puede emplearse sin entrada manual (se elige la
  primera por orden de nombre). Si no existe, declara una receta específica; se
  rechaza el caso en vez de fabricar números o crear una portada vacía.
- El comprobador contrasta las huellas con el manifiesto de kits de cada fascículo
  y con los bytes realmente archivados. Comprueba cobertura completa, no permite
  rutas huérfanas, fuentes o imágenes duplicadas, dimensiones erróneas ni tamaños
  excesivos. Las referencias externas, scripts y eventos de SVG no se renderizan.
  No equivale a una firma digital ni a una verificación de la veracidad del experimento.
- La validación no requiere librerías visuales o reconstruir los píxeles en CI.
  Distintas versiones de rsvg, fuentes o WebP pueden cambiar el resultado rasterizado
  sin cambiar los datos; cuando se actualiza una tarjeta, se revisa visualmente y se
  versiona el manifiesto actualizado junto con ella.

Para F21 y siguientes, sincroniza el cuaderno y su kit/manifiesto desde el libro,
ejecuta el generador y revisa las tarjetas por fascículo (contact sheet y tamaño
completo, especialmente figuras muy anchas). El chequeo del README ya incluye
`generar_previsualizaciones.py --check`: falla si falta una vista, si el origen ha
cambiado o si el archivo no coincide con lo registrado. No hay que mantener otra
lista de cuadernos a mano.

Licencia: se aplican los mismos términos del repositorio (MIT para código,
CC BY 4.0 para el contenido didáctico original; se mantienen las atribuciones
y condiciones de los materiales de terceros, cuando correspondan).


En la revisión de pedagogía los cuadernos cambian de huella, pero el ZIP original y
las fuentes de sus imágenes no cambian. Se reconcilian las huellas de notebook y
manifiesto; no se vuelven a renderizar imágenes que siguen representando exactamente
la misma evidencia. Las figuras nuevas de Run All se calculan y aparecen dentro del
cuaderno, no se confunden con una captura de Colab.
Si solo cambia la explicación/código de interacción del notebook y no el ZIP,
actualiza su manifiesto de serie y ejecuta
`python scripts/generar_previsualizaciones.py --actualizar-huellas-cuaderno`.
Este modo rechaza cualquier cambio en fuente, receta, imagen, huella de ZIP o
inventario, en vez de actualizar silenciosamente la evidencia.
