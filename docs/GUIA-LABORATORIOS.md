<!-- Generado por scripts/generar_guia_laboratorios.py; no editar a mano -->

# Guía docente de laboratorios autónomos

Esta guía cubre los 141 cuadernos de las series autónomas. La [guía de la edición 1.1](GUIA-DOCENTE.md) conserva las respuestas desarrolladas de los ejercicios originales (incluido el cuaderno cero).

Cada ficha recoge literalmente la pregunta y la evidencia que el cuaderno propone contrastar. El ZIP incorporado, identificado por SHA-256, es la fuente del código, los datos, las pruebas, el README de la práctica y sus referencias. No se inventan soluciones ni un tiempo estimado de ejecución para los capítulos nuevos.

## Cómo preparar una sesión

1. Lee el capítulo enlazado y la pregunta; pide una hipótesis antes de abrir la evidencia.
2. Pulsa Ejecutar todas en Google Colab CPU. Usa bibliotecas preinstaladas sin instalar paquetes, crear venv ni reiniciar; conserva las cifras de referencia y las nuevas por separado. Lee los casos F13.08, F14.08/11/12 y F17.08 en la auditoría de compatibilidad. Si usas Jupyter local, prepara antes el entorno fijado.
3. Comprueba los invariantes y controles negativos. Cambia en una copia un único supuesto del contrato, y escribe qué predices que ocurrirá y qué observaste.
4. Pide una entrega con hipótesis, código/contrato, evidencia, comparación, denominadores, limitaciones y conclusión. No premies solo una cifra más alta; también se aprende de rechazos, incertidumbre o modelos que fallan la puerta de calidad.
5. En cuadernos con fases validate y score, detén la sesión después de validación: conserva el recibo antes de abrir la prueba. No selecciones método o cambies criterios a partir de la prueba reservada.

Los resultados dependen del contrato y de la precisión/entorno numérico. Los datos sintéticos no acreditan precisión ni SLA de sistemas reales; los casos reales archivados de series temporales y grafos deben interpretarse según su procedencia y corte. Los experimentos no requieren API ni GPU; F14 permite reproducir inferencia Chronos con descarga de pesos públicos fijados, aparte de la verificación offline.

<a name="facsimil-13"></a>

## Facsímil 13 · Entrenamiento y adaptación de modelos

### C01 · Antes de entrenar: datos, contrato y referencias

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2013/01-contrato-experimento.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/01-contrato-experimento.ipynb) · 39 celdas

**Pregunta.** Un corpus no es un conjunto de números que aparecen solos. Vamos a obtener tres referencias y comprobar qué ocurre cuando alguien cuela una copia en validación.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** biblioteca estándar.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Del texto a los lotes: tokenizador y contrato de entrenamiento

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb) · 42 celdas

**Pregunta.** Una etiqueta menos puede cambiar una medida sin cambiar una sola predicción. Construye entradas desplazadas y comprueba la cobertura de EOS, especialmente en las secuencias de longitud 65.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** biblioteca estándar.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Entrenar un micro-Transformer: del lote a la curva de aprendizaje

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2013/03-micro-transformer.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/03-micro-transformer.ipynb) · 40 celdas

**Pregunta.** Por fin ponemos una red detrás de la misma pregunta. No cambiamos el vocabulario ni los objetivos: cambiamos el estimador de probabilidad y medimos qué aprende.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`, `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Checkpoints y una ejecución que se puede reanudar

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb) · 40 celdas

**Pregunta.** No basta con guardar los pesos. Vamos a contrastar una ejecución continua con una que se interrumpe y restaura, controlando el estado completo.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`, `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Adaptar un modelo: ajuste supervisado y LoRA

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2013/05-sft-lora.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/05-sft-lora.ipynb) · 42 celdas

**Pregunta.** La supervisión es un objetivo; LoRA es una manera de parametrizar el cambio. Mantenemos las mismas muestras de adaptación y comparamos contra la base y el ajuste completo.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Memoria, precisión y entrenamiento distribuido

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb) · 47 celdas

**Pregunta.** Contar parámetros y medir la memoria de proceso no responden a la misma pregunta. Medimos tensores reales y contrastamos acumulación ponderada con una media que no lo está.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Sobreajuste, olvido y regresiones

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb) · 41 celdas

**Pregunta.** Un candidato debe superar más de una medida. Antes del test estudiamos la degradación por grupo, un control de memorización y una puerta de aceptación explícita.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Lo que deberías saber: entrenamiento, adaptación y laboratorio integrador

[Capítulo](https://iaparagentecuriosa.com/fasciculo-13/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb) · 42 celdas

**Pregunta.** Cerramos la cadena. El gate de C07 ya está congelado, y la única evaluación final se refiere a la base, no a una búsqueda del candidato que luce mejor.

**Evidencia que debes contrastar.** No basta con que el programa termine: interpreta las cifras, identifica los denominadores y localiza los controles.

**Entorno del kit.** `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

<a name="facsimil-14"></a>

## Facsímil 14 · Series temporales y predicción

### C01 · Anatomía de una serie temporal

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2014/01-anatomia-serie.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/01-anatomia-serie.ipynb) · 40 celdas

**Pregunta.** ¿Qué significa que una demanda horaria tenga una unidad de potencia y no de energía?

**Evidencia que debes contrastar.** Contrasta una semana de ambas áreas, sus rangos y patrones diarios; localiza la diferencia de unidad y el efecto de perder una hora.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Calidad del dato, frecuencia, calendarios y valores ausentes

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb) · 43 celdas

**Pregunta.** ¿Cómo distinguir horas realmente ausentes, etiquetas locales repetidas y valores ajustados?

**Evidencia que debes contrastar.** Identifica las posiciones afectadas, la duración de la ausencia, las banderas del origen y el contraejemplo temporal; no confundas la serie ajustada con una verdad observada.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Tendencia, estacionalidad y descomposición

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb) · 46 celdas

**Pregunta.** ¿Qué estructura temporal aparece en la demanda y qué parte es solo descriptiva?

**Evidencia que debes contrastar.** Inspecciona la ACF, el periodo dominante, los componentes de la descomposición y la diferencia entre estimación retrospectiva y causal.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `statsmodels==0.15.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Ventanas, variables exógenas y fuga de información

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb) · 48 celdas

**Pregunta.** ¿Cómo saber si una ventana de 24 horas está utilizando una observación que todavía no existe?

**Evidencia que debes contrastar.** Compara la forma de la matriz, el corte interno de entrenamiento y las predicciones, no solo el error sorprendentemente bajo del modelo con fuga.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Modelos clásicos: naïve, ETS, ARIMA y SARIMA

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb) · 52 celdas

**Pregunta.** ¿Puede un modelo clásico superar a un patrón diario sin complicar en exceso el problema?

**Evidencia que debes contrastar.** Lee las predicciones y errores de cada candidato por horizonte, comprueba los parámetros ajustados solo con entrenamiento y la incertidumbre de la comparación.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`, `statsmodels==0.15.0`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Machine learning: regresión y árboles de decisión

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2014/06-machine-learning.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/06-machine-learning.ipynb) · 51 celdas

**Pregunta.** ¿Qué gana una regresión o un árbol al transformar el histórico en variables?

**Evidencia que debes contrastar.** Compara la regresión directa, el árbol y lag24; analiza el sesgo y una hora en la que el modelo falle aunque mejore el MAE global.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`, `scikit-learn==1.10.0`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Redes neuronales: LSTM, TCN y Transformers

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2014/07-redes-neuronales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/07-redes-neuronales.ipynb) · 44 celdas

**Pregunta.** ¿Qué aporta el sesgo inductivo de una red recurrente, una convolución temporal o la atención?

**Evidencia que debes contrastar.** Contrasta parámetros, ventanas, curvas y predicciones para un origen difícil; distingue capacidad de representación y rendimiento observado.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Modelos fundacionales: Chronos y comparación zero-shot

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb) · 47 celdas

**Pregunta.** ¿Cómo evaluar un modelo fundacional que nunca hemos ajustado a nuestro conjunto?

**Evidencia que debes contrastar.** Contrasta medianas, cuantiles, cobertura empírica y anchura; distingue reproducir inferencia y recalcular desde predicciones archivadas.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `chronos-forecasting==3.0.0`, `transformers==5.27.1`, `huggingface_hub==2.8.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Predicción multivariante y jerárquica

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb) · 36 celdas

**Pregunta.** ¿Por qué predecir cada serie y su suma independientemente puede violar la propia aritmética?

**Evidencia que debes contrastar.** Mide el error por nodo y total didáctico, compara la pérdida de coherencia y el efecto de agregar otra serie como covariable histórica.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Detección de anomalías y cambios de régimen

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb) · 36 celdas

**Pregunta.** ¿Es un pico inesperado una anomalía del sistema, un fallo del sensor o una variación estacional?

**Evidencia que debes contrastar.** Compara alertas, falsos positivos sobre ejemplos etiquetados y latencia de detección; separa ejemplos sintéticos y alertas reales sin etiquetas.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Backtesting, intervalos de predicción, calibración y monitorización

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb) · 31 celdas

**Pregunta.** ¿Cómo se elige un pronosticador y se estima un intervalo sin mirar la respuesta del examen?

**Evidencia que debes contrastar.** Inspecciona los denominadores y residuos máximos diarios, el orden finito del cuantil y las reglas de alerta de monitorización.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Laboratorio integrador: predicción eléctrica real a 24 horas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-14/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb) · 31 celdas

**Pregunta.** ¿Podemos entregar una decisión reproducible sobre predicción eléctrica real sin ajustar después del test?

**Evidencia que debes contrastar.** Inspecciona los pronósticos archivados, MAE, MASE, cobertura marginal y simultánea y el informe de decisión; reproduce la inferencia opcional cuando dispongas del peso fijado.

Inspecciona los JSON obtenidos (donde existan) y los archivos de salida. No todos los números tienen el mismo denominador.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

<a name="facsimil-15"></a>

## Facsímil 15 · IA generativa más allá del texto: imagen, vídeo y audio

### C01 · Distribuciones conjuntas, marginales y colapso

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb) · 32 celdas

**Pregunta.** ¿Pueden dos generadores con marginales perfectos tener distinta cobertura de la distribución conjunta?

**Evidencia que debes contrastar.** Contrasta los tres modelos y sus conteos, masa prohibida, variación total y cobertura en output/metrics.json.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Auditar el contrato train y validación de F15

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2015/02-datos-contrato.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/02-datos-contrato.ipynb) · 32 celdas

**Pregunta.** ¿Cómo detectar una fuga o una composición reservada antes de entrenar un generador?

**Evidencia que debes contrastar.** Recoge los campos partitions, identity_overlap, pixel_hash_overlap y negative_control de output/metrics.json.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Reconstrucción, regularización variacional y cuantización

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2015/03-espacios-latentes.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/03-espacios-latentes.ipynb) · 35 celdas

**Pregunta.** ¿Qué cambia al regularizar o cuantizar un latente de ocho dimensiones?

**Evidencia que debes contrastar.** Recoge la reconstrucción, KL, uso del codebook y visualizaciones producidas a partir de output/examples.npz y output/metrics.json.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Probabilidad causal de tokens y adversario bidimensional

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb) · 35 celdas

**Pregunta.** ¿Por qué un modelo de tokens causal puede predecir mejor sin garantizar formas buenas, y una GAN válida perder cobertura?

**Evidencia que debes contrastar.** Lee validation_nll_nats_token, image_generations y gan_fixture de output/metrics.json junto con las muestras archivadas.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Difusión hacia delante comprobada mediante momentos gaussianos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2015/05-difusion-forward.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/05-difusion-forward.ipynb) · 33 celdas

**Pregunta.** ¿La implementación directa y la cadena conservan los mismos momentos condicionados?

**Evidencia que debes contrastar.** output/metrics.json, output/powers.svg y output/images.svg con tiempos y coeficientes identificados.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Entrenar un microdenoiser incondicional y medirlo sin selección visual

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2015/06-denoiser-unet.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/06-denoiser-unet.ipynb) · 36 celdas

**Pregunta.** ¿Una pérdida de ruido reducida demuestra que un generador cubre todas las formas?

**Evidencia que debes contrastar.** output/config.json, output/metrics.json, output/model.safetensors, output/samples.npz y las dos figuras.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Comparar DDPM y DDIM sobre el mismo checkpoint y ruido inicial

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2015/07-sampling.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/07-sampling.ipynb) · 36 celdas

**Pregunta.** ¿Reducir evaluaciones de red preserva automáticamente la distribución de salida?

**Evidencia que debes contrastar.** output/metrics.json, output/comparisons.npz, output/samples.svg y output/metrics.svg.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Generación condicionada: embeddings, atención y classifier-free guidance

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2015/08-condicionamiento.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/08-condicionamiento.ipynb) · 42 celdas

**Pregunta.** ¿Qué cambia cuando el mismo denoiser aprende con una condición y también sin ella?

**Evidencia que debes contrastar.** Contrasta exactitud aproximada de forma y color, válidas, diversidad intra-condición, NFE y cuadrícula de muestras de output/metrics.json y output/samples.svg.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Difusión latente: comprimir, generar y decodificar

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2015/09-difusion-latente.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/09-difusion-latente.ipynb) · 42 celdas

**Pregunta.** ¿Dónde se gana y dónde se pierde información cuando la difusión ocurre en un espacio latente?

**Evidencia que debes contrastar.** Inspecciona la compresión, MSE de reconstrucción, métricas aproximadas de condiciones, latentes normalizados y mosaico de output/metrics.json y output/samples.svg.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Diffusion Transformers: parches, atención y escalado

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2015/10-dit.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/10-dit.ipynb) · 45 celdas

**Pregunta.** ¿Qué hace el tamaño de parche a un Transformer denoiser con presupuesto limitado?

**Evidencia que debes contrastar.** Compara output/metrics.json y output/patch2/metrics.json, tamaños de token, número de pares de atención, NFE, parámetros y adherencia condicional.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Entrenar un campo condicional y recorrerlo con Euler

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2015/11-flow-matching.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/11-flow-matching.ipynb) · 37 celdas

**Pregunta.** ¿Aprender a predecir una velocidad garantiza que podamos generar las formas y colores solicitados?

**Evidencia que debes contrastar.** Lee output/metrics.json, output/config.json y las dos figuras de output para confrontar el objetivo de ajuste con las muestras generadas.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Comparar solvers y destilar un alumno de un paso

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2015/12-pocos-pasos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/12-pocos-pasos.ipynb) · 34 celdas

**Pregunta.** ¿Una sola evaluación de la red reproduce el resultado de muchas evaluaciones sin sacrificar la calidad?

**Evidencia que debes contrastar.** Contrasta output/metrics.json, las muestras pareadas de output/samples.npz y la huella de data/teacher.safetensors.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · Editar un agujero sin alterar la región conocida

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2015/13-edicion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/13-edicion.ipynb) · 34 celdas

**Pregunta.** ¿Conservar exactamente los píxeles conocidos garantiza una reconstrucción correcta de la región editable?

**Evidencia que debes contrastar.** Contrasta output/metrics.json, output/samples.npz y la figura de tres mecanismos con la misma referencia.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · Vídeo generativo: movimiento y coherencia temporal

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2015/14-video.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/14-video.ipynb) · 34 celdas

**Pregunta.** ¿Puede un criterio espacial distinguir dos colecciones con exactamente los mismos fotogramas en cada instante, pero con distinta asociación temporal?

**Evidencia que debes contrastar.** Compara `output/metrics.json`, `output/clips.npz` y `output/contact.svg`; verifica igualdad exacta del multiconjunto de fotogramas por tiempo y mide aceleración.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Audio generativo: señales, espectrogramas y efectos de sonido

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2015/15-audio.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/15-audio.ipynb) · 34 celdas

**Pregunta.** ¿Puede una medida de magnitud espectral global verificar que un efecto sonoro ocurre en el instante requerido?

**Evidencia que debes contrastar.** Comprueba `output/metrics.json`, las dos formas de onda en `output/waveforms.svg` y los espectrogramas de `output/spectrogram.svg` con las magnitudes globales.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Generación 3D y coherencia geométrica

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2015/16-generacion-3d.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/16-generacion-3d.ipynb) · 37 celdas

**Pregunta.** ¿Puede un conjunto de vistas individualmente correctas pertenecer a escenas incompatibles al asociarlas entre cámaras?

**Evidencia que debes contrastar.** Contrasta `output/scenes.npz`, `output/metrics.json` y `output/reprojection.svg`; reconstruye con XY y XZ y verifica YZ fuera del ajuste.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Evaluación y producción de sistemas generativos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb) · 45 celdas

**Pregunta.** ¿Puede un generador seguir todas las condiciones solicitadas y aun así fracasar en diversidad, integridad o novedad respecto a entrenamiento?

**Evidencia que debes contrastar.** Contrasta el acierto conjunto, los cortes, la cobertura de categorías, las coincidencias exactas y los falsos positivos y negativos de output/metrics.json.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · Procedencia, autenticidad y derechos del contenido generado

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2015/18-procedencia.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/18-procedencia.ipynb) · 40 celdas

**Pregunta.** ¿Qué demuestra una firma digital válida si los bytes de la imagen han cambiado, la clave no pertenece a nuestra política o una declaración relaciona el artefacto con un padre incorrecto?

**Evidencia que debes contrastar.** Inspecciona las huellas y los cuatro estados de verificación de output/metrics.json junto con los PNG, manifiestos y firmas originales conservados.

**Entorno del kit.** biblioteca estándar.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C19 · Kit F15 C19: comparación y prueba independiente de un generador

[Capítulo](https://iaparagentecuriosa.com/fasciculo-15/#capitulo-19) · [Cuaderno](../Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb) · 35 celdas

**Pregunta.** ¿Podemos aceptar un generador que produce imágenes plausibles pero no respeta todas las condiciones solicitadas?

**Evidencia que debes contrastar.** Lee `evidence/validation.json`, `evidence/freeze.json` y `output/test-report.json`; compara aciertos conjuntos, peor grupo, validez, copias, NFE y figuras de la ejecución.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

<a name="facsimil-16"></a>

## Facsímil 16 · Aprendizaje sobre grafos y redes neuronales de grafos (GNN)

### C01 · Del dato aislado al grafo: contrato, nodos y relaciones

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb) · 40 celdas

**Pregunta.** ¿Qué se pierde al proyectar relaciones tipadas y temporales a un grafo simple?

**Evidencia que debes contrastar.** Cuentas, pares por tipo y pares espurios en metrics.json.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Teoría de grafos y representación matricial

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2016/02-matrices-grafos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/02-matrices-grafos.ipynb) · 40 celdas

**Pregunta.** ¿Qué conserva cada representación y qué calcula realmente una multiplicación matricial?

**Evidencia que debes contrastar.** Igualdades matriciales, tamaños y espectro en metrics.json.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Centralidad, comunidades y algoritmos clásicos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb) · 40 celdas

**Pregunta.** ¿Por qué grado, intermediación y comunidad no describen lo mismo?

**Evidencia que debes contrastar.** Clasificaciones, modularidad, componentes y control puente en metrics.json.

**Entorno del kit.** `numpy==2.5.5`, `networkx==3.7`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Embeddings de nodos: DeepWalk y node2vec

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb) · 40 celdas

**Pregunta.** ¿Cambian los vecindarios al variar el sesgo y la semilla de las caminatas?

**Evidencia que debes contrastar.** Homofilia, Jaccard de vecinos y visitas de retorno en metrics.json.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Message passing: aprender agregando vecinos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2016/05-message-passing.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/05-message-passing.ipynb) · 44 celdas

**Pregunta.** ¿Aporta información predictiva agregar datos de vecinos?

**Evidencia que debes contrastar.** output/metrics.json y output/results.svg

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · GCN desde cero: normalización y clasificación de nodos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2016/06-gcn.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/06-gcn.ipynb) · 44 celdas

**Pregunta.** ¿Mejora la propagación normalizada la predicción sin aumentar parámetros?

**Evidencia que debes contrastar.** output/metrics.json y output/results.svg

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · GraphSAGE: muestreo y aprendizaje inductivo

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2016/07-graphsage.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/07-graphsage.ipynb) · 44 celdas

**Pregunta.** ¿Qué cambia al muestrear vecinos y al transferir a otro grafo?

**Evidencia que debes contrastar.** output/metrics.json y output/results.svg

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · GAT: atención sobre vecindarios

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2016/08-gat.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/08-gat.ipynb) · 44 celdas

**Pregunta.** ¿Aprender pesos de atención mejora validación y qué muestran sus coeficientes?

**Evidencia que debes contrastar.** output/metrics.json y output/results.svg

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Clasificar nodos y predecir enlaces sin contaminar las particiones

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2016/09-tareas-grafos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/09-tareas-grafos.ipynb) · 33 celdas

**Pregunta.** ¿Cuándo dividir un grafo para medir de forma honesta clasificación y predicción de aristas?

**Evidencia que debes contrastar.** output/metrics.json: 80/80/80 nodos, 749/188 aristas, AP/AUC de baselines y control de fuga.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Grafos heterogéneos y temporales

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb) · 33 celdas

**Pregunta.** ¿Qué cambia al conservar los tipos y exigir que los eventos fueran conocidos al tomar la decisión?

**Evidencia que debes contrastar.** output/metrics.json: 1548 eventos, 1634 pares train, 480 val y AUC de tres controles, sin puntuar reserva.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Recomendadores basados en grafos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2016/11-recomendadores.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/11-recomendadores.ipynb) · 36 celdas

**Pregunta.** ¿Qué mejora la coocurrencia frente a popularidad y qué casos quedan sin personalizar?

**Evidencia que debes contrastar.** output/metrics.json: 640 interacciones, 300 relevantes, 100 usuarios y 80 ítems; 20 usuarios fríos.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Graph Transformers: atención global, posiciones y escalabilidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2016/12-graph-transformers.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/12-graph-transformers.ipynb) · 33 celdas

**Pregunta.** ¿Qué aporta globalidad frente a un vecindario y cuánto cuesta ejecutar todos los pares?

**Evidencia que debes contrastar.** output/metrics.json: Aciertos en 80 val, pares 2114 frente a 57600 y escalado con n=120,240,480,960.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · Grafos de conocimiento: triples, TransE y ComplEx

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb) · 40 celdas

**Pregunta.** ¿Cómo afecta la familia de puntuación a relaciones orientadas y al ranking de hechos faltantes?

**Evidencia que debes contrastar.** metrics.json; ranking raw/filtrado por consulta y control algebraico.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · Aprendizaje autosupervisado: autoencoders y contraste sobre grafos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2016/14-autosupervisado.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/14-autosupervisado.ipynb) · 38 celdas

**Pregunta.** ¿Aprender reconstrucción de aristas o correspondencias de vistas produce información útil para una sonda de nodos?

**Evidencia que debes contrastar.** metrics.json, AUC de 187/187 pares y 80 predicciones por sonda.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Clasificar grafos completos: pooling, readout y aplicaciones moleculares

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb) · 37 celdas

**Pregunta.** ¿Qué información conserva un readout de grafos y qué pierde ante cambios de cardinalidad o estructura?

**Evidencia que debes contrastar.** metrics.json, resultados por familia y controles deterministas.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Aprendizaje geométrico: simetrías, invariancia y equivarianza

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb) · 29 celdas

**Pregunta.** ¿Es suficiente ajustar bien desplazamientos en una orientación para asegurar que la predicción se transforma como un vector?

**Evidencia que debes contrastar.** Entrega output/metrics.json original y la tabla de residuales máximos por transformación para la modificación, junto a los RMSE de validación separados.

**Entorno del kit.** `numpy==2.5.5`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Expresividad y límites: Weisfeiler–Lehman, oversmoothing y oversquashing

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2016/17-expresividad-limites.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/17-expresividad-limites.ipynb) · 29 celdas

**Pregunta.** ¿Cómo puedes distinguir una colisión estructural de una homogeneización de estados y una pérdida de sensibilidad con la distancia?

**Evidencia que debes contrastar.** Entrega output/metrics.json con histogramas por ronda, energía y varianza por profundidad, número de hojas y sensibilidad individual y total.

**Entorno del kit.** `numpy==2.5.5`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · Generación de grafos: modelos generativos y difusión discreta

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2016/18-generacion-grafos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/18-generacion-grafos.ipynb) · 32 celdas

**Pregunta.** ¿Puede una difusión categórica exacta recuperar un prior aprendido de grafos pequeños y qué nos dicen realmente conectividad, cobertura y variación total?

**Evidencia que debes contrastar.** Entrega output/metrics.json con frecuencias de cuatro familias, conectividad, cobertura, número de estados etiquetados y distancia de variación total sobre 1024 muestras por método.

**Entorno del kit.** `numpy==2.5.5`, `networkx==3.7`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C19 · Evaluar grafos: fugas, escalabilidad, explicabilidad y criterios de entrega

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-19) · [Cuaderno](../Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb) · 46 celdas

**Pregunta.** ¿pueden cambiar las métricas de un grafo sin que el algoritmo cambie, simplemente al introducir información que no estaba disponible?

**Evidencia que debes contrastar.** output/metrics.json conserva huella, política, denominadores, scores, cortes de grado y clase, cambios de características, costes y comprobaciones con decisión.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C20 · Lo que deberías saber: laboratorio integrador con HF//RADAR

[Capítulo](https://iaparagentecuriosa.com/fasciculo-16/#capitulo-20) · [Cuaderno](../Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb) · 42 celdas

**Pregunta.** ¿Una GNN anticipa nuevas relaciones autor–tarea mejor que una referencia sencilla, y sabemos cuándo no entregarla?

**Evidencia que debes contrastar.** output/validation.json, evidence/freeze.json y output/test.json: huellas, denominadores por intervalo, aristas recuperadas y decisión congelada.

**Entorno del kit.** `numpy==2.5.5`, `torch==2.16.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

<a name="facsimil-17"></a>

## Facsímil 17 · Optimización matemática y toma de decisiones con IA

### C01 · De la predicción a la decisión: contrato de optimización

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2017/01-prediccion-decision.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/01-prediccion-decision.ipynb) · 39 celdas

**Pregunta.** ¿Predecir mejor significa decidir mejor?

**Evidencia que debes contrastar.** Métricas, asignaciones factibles y huella de la instancia en output/metrics.json.

**Entorno del kit.** biblioteca estándar.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Geometría de la región factible y convexidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2017/02-convexidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/02-convexidad.ipynb) · 46 celdas

**Pregunta.** Geometría de la región factible y convexidad ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Optimización continua: gradientes, Hessianos y convergencia

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2017/03-gradientes.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/03-gradientes.ipynb) · 47 celdas

**Pregunta.** Optimización continua: gradientes, Hessianos y convergencia ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Restricciones no lineales, Lagrange y condiciones KKT

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2017/04-kkt.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/04-kkt.ipynb) · 46 celdas

**Pregunta.** Restricciones no lineales, Lagrange y condiciones KKT ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Programación lineal: del contrato al solver

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2017/05-programacion-lineal.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/05-programacion-lineal.ipynb) · 45 celdas

**Pregunta.** Programación lineal: del contrato al solver ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Dualidad y sensibilidad: cuánto vale una unidad de capacidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2017/06-dualidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/06-dualidad.ipynb) · 45 celdas

**Pregunta.** Dualidad y sensibilidad: cuánto vale una unidad de capacidad ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Programación entera mixta: decisiones indivisibles

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2017/07-entera-mixta.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/07-entera-mixta.ipynb) · 47 celdas

**Pregunta.** Programación entera mixta: decisiones indivisibles ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Programación por restricciones y CP-SAT

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2017/08-cp-sat.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/08-cp-sat.ipynb) · 50 celdas

**Pregunta.** Programación por restricciones y CP-SAT ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `ortools==9.15.6755`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Flujos, emparejamiento y asignación sobre grafos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2017/09-flujos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/09-flujos.ipynb) · 48 celdas

**Pregunta.** Flujos, emparejamiento y asignación sobre grafos ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Mochilas, presupuesto y selección de tareas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2017/10-mochila.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/10-mochila.ipynb) · 48 celdas

**Pregunta.** Mochilas, presupuesto y selección de tareas ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Scheduling de recursos: makespan, colas, precedencias y SLA

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2017/11-scheduling.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/11-scheduling.ipynb) · 48 celdas

**Pregunta.** Scheduling de recursos: makespan, colas, precedencias y SLA ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Optimización de rutas y secuencias

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2017/12-rutas.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/12-rutas.ipynb) · 47 celdas

**Pregunta.** Optimización de rutas y secuencias ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · Heurísticas, metaheurísticas y métodos híbridos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2017/13-heuristicas.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/13-heuristicas.ipynb) · 47 celdas

**Pregunta.** Heurísticas, metaheurísticas y métodos híbridos ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · Optimización multiobjetivo: coste, calidad y latencia

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2017/14-pareto.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/14-pareto.ipynb) · 47 celdas

**Pregunta.** Optimización multiobjetivo: coste, calidad y latencia ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Optimización estocástica: escenarios y recourse

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2017/15-estocastica.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/15-estocastica.ipynb) · 46 celdas

**Pregunta.** Optimización estocástica: escenarios y recourse ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Robustez, restricciones probabilísticas y riesgo de cola

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2017/16-robustez.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/16-robustez.ipynb) · 49 celdas

**Pregunta.** Robustez, restricciones probabilísticas y riesgo de cola ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Aprendizaje orientado a decisiones: predict-then-optimize y más allá

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb) · 50 celdas

**Pregunta.** Aprendizaje orientado a decisiones: predict-then-optimize y más allá ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · Laboratorio integrador: de la previsión de demanda a una decisión auditable

[Capítulo](https://iaparagentecuriosa.com/fasciculo-17/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb) · 47 celdas

**Pregunta.** Laboratorio integrador: de la previsión de demanda a una decisión auditable ¿Qué cambia en una decisión de IA y cómo lo verificas?

**Evidencia que debes contrastar.** Resultados ejecutados en output/metrics.json y gráfica generada en output/results.svg.

**Entorno del kit.** `numpy==2.5.5`.

**Evaluación por fases.** Validación, congelación del recibo y prueba posterior.

<a name="facsimil-18"></a>

## Facsímil 18 · Aprendizaje estadístico y teoría de la generalización

### C01 · El espejismo de la selección: aprender frente a acertar por casualidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2018/01-seleccion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/01-seleccion.ipynb) · 47 celdas

**Pregunta.** Cambia el número de candidatos a uno y calcula la probabilidad exacta.

**Evidencia que debes contrastar.** En mil repeticiones compara el máximo empírico de 256 monedas con una muestra fresca de 200 aciertos. Calcula exactamente la cola binomial para 28/40 y el complemento del producto; registra tasa observada 0,871, probabilidad teórica 0,88143, máximo medio 0,719325 y prueba fresca media 0,501075. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Riesgo empírico y poblacional: concentración bajo hipótesis explícitas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb) · 43 celdas

**Pregunta.** Calcula la cota para n=100 y epsilon=0,15; explica por qué no es la probabilidad exacta.

**Evidencia que debes contrastar.** Compara n=20,100,500, p=0,35, epsilon=0,15 y 10.000 repeticiones. Contrasta cola exacta 0,23998/0,002234/4,526e−12 con cotas de Hoeffding y frecuencia simulada; control perfectamente dependiente permanece en 1. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Capacidad de una clase: VC, PAC y complejidad de Rademacher

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2018/03-capacidad-vc.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/03-capacidad-vc.ipynb) · 43 celdas

**Pregunta.** Escribe los ocho etiquetados de tres puntos y demuestra cuál no puede realizar un único intervalo.

**Evidencia que debes contrastar.** Enumera n+1 umbrales y 1+n(n+1)/2 intervalos; n=12 da 13 frente a 79 patrones y complejidad empírica 0,39222 frente a 0,56944. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Sesgo, varianza y error irreducible

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb) · 43 celdas

**Pregunta.** Reproduce la identidad MSE latente = sesgo² + varianza.

**Evidencia que debes contrastar.** Repite 180 conjuntos con n=24, sin(pi x) y ruido sigma=0,3. Grado 1 MSE latente 0,177405, grado 3 0,020811, grado 9 76,510337. Comprueba identidad de descomposición; ruido irreducible 0,09. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Regresión lineal y mínimos cuadrados: diseño, rango e identificabilidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2018/05-regresion-lineal.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/05-regresion-lineal.ipynb) · 43 celdas

**Pregunta.** Recomputa X transpuesta por residual; verifica ortogonalidad.

**Evidencia que debes contrastar.** 80 observaciones, dos columnas casi idénticas. Verifica ecuaciones normales, rango y números singulares. Cambia y en la dirección casi nula y cuantifica cuánto cambia w y cuánto cambia predicción latente. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Regularización: ridge, Lasso y elastic net

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2018/06-regularizacion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/06-regularizacion.ipynb) · 43 celdas

**Pregunta.** Explica por qué alpha no es directamente comparable entre Ridge y Lasso de sklearn.

**Evidencia que debes contrastar.** Doce candidatos de tres familias y cuatro alphas. Lasso 0,1 seleccionada por MSE val 0,4070; 13 coeficientes no nulos; prueba solo de elegida 0,59867. Ridge 80 no nulos. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Clasificación logística: pérdidas propias, probabilidad y decisiones

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2018/07-logistica.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/07-logistica.ipynb) · 43 celdas

**Pregunta.** Calcula logit y sigmoide para probabilidad 0,8.

**Evidencia que debes contrastar.** Logística, referencia constante, oráculo latente y logits multiplicados por cuatro. Exactitud logística y sobreconfianza 0,75429; log-loss 0,50646 frente a 0,90003; Brier 0,16861 vs 0,20173. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Vecinos, métricas y geometría de alta dimensión

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2018/08-vecinos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/08-vecinos.ipynb) · 43 celdas

**Pregunta.** Calcula dos distancias cuando una variable está en metros o milímetros.

**Evidencia que debes contrastar.** Señal depende de dos atributos; se añaden dimensiones irrelevantes. Ratio mínimo/máximo 0,00194→0,23872→0,50510 para una consulta; exactitud prueba de elegidos 0,8667→0,8367→0,7033. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Árboles de decisión: impureza, particiones y control de profundidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2018/09-arboles.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/09-arboles.ipynb) · 43 celdas

**Pregunta.** Calcula Gini de [0,0,1,1] y tras un corte puro.

**Evidencia que debes contrastar.** CART en XOR ruidoso. Profundidad 4: train 0,888/val 0,778; profundidad 16: train 1/val 0,712. Comprueba ganancia manual 0,5 de división pura y control de división vacía. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Bagging y Random Forest: diversidad, bootstrap y promedios

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2018/10-bagging.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/10-bagging.ipynb) · 43 celdas

**Pregunta.** Deriva la identidad de diversidad del error cuadrático.

**Evidencia que debes contrastar.** Bosque y bagging en regresión no lineal. Media MSE individual 2,05047; ensemble 1,19873; diversidad 0,85175. Verifica identidad cuadrática y variante de un árbol. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Boosting: aproximación aditiva y descenso en espacio de funciones

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2018/11-boosting.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/11-boosting.ipynb) · 43 celdas

**Pregunta.** Deriva pseudo-residuo de MSE y de pérdida logística.

**Evidencia que debes contrastar.** Ajuste explícito de 50 árboles de profundidad dos a residuos, tasa 0,15. Val base 0,64893→0,13315; train 0,70340→0,04832; mejor etapa 50. Variante rate=0 permanece fija. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Kernels y máquinas de soporte vectorial: margen y no linealidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2018/12-kernels-svm.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/12-kernels-svm.ipynb) · 42 celdas

**Pregunta.** Escribe restricciones de margen duro y blando.

**Evidencia que debes contrastar.** Nueve RBF en validación. C=10,gamma=1 obtiene 0,99; prueba 0,9775 contra lineal fijo 0,695. Gram simétrica PSD de 25 puntos; control gamma=0 matriz unos. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · Clustering: estructura latente, objetivos e inicialización

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2018/13-clustering.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/13-clustering.ipynb) · 42 celdas

**Pregunta.** Calcula centroides para puntos unidimensionales.

**Evidencia que debes contrastar.** Implementa Lloyd y seis semillas. Caso separado converge en objetivo 226,16 y ARI 0,98887; variante de solapamiento sigma 1,4 distingue mínimos e ARI. Control k=1. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · PCA y reducción dimensional: espectro frente a señal

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2018/14-pca.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/14-pca.ipynb) · 43 celdas

**Pregunta.** Deriva reconstrucción ortogonal de un vector.

**Evidencia que debes contrastar.** Tres componentes, etiqueta depende del eje de baja varianza. Dos PCs conservan 99,93657 % de varianza y logístico obtiene 0,465; tres conserva 100 % y obtiene 0,945. Dimensiones predeclaradas, no usar test para selección. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Selección de modelos: multiplicidad, validación e inferencia honesta

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb) · 43 celdas

**Pregunta.** Calcula el máximo esperado mediante CDF de binomial.

**Evidencia que debes contrastar.** 2000 repeticiones con candidatos p=0,65, val n80, prueba n500. Al pasar M1→256, máximo medio 0,64988→0,79496, prueba ~0,65. Variante con uno realmente mejor p=0,70 mide frecuencia de selección correcta. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Cambio de distribución: covariate, label y concept shift

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2018/16-shift.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/16-shift.ipynb) · 43 celdas

**Pregunta.** Distingue los tres tipos de cambio mediante factorizaciones de conjunta.

**Evidencia que debes contrastar.** Con modelo entrenado en fuente discrimina regímenes i.i.d., covariate y concepto; Brier 0,14436,0,06609,0,56018. Otro generador preserva condicional de clase, prior pasa 0,5 a 0,8: Brier 0,11513→0,08009 tras corrección de prior conocido. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Incertidumbre sobre rendimiento: intervalos, grupos y cobertura

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2018/17-incertidumbre.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/17-incertidumbre.ipynb) · 44 celdas

**Pregunta.** Calcula Wilson en k=0,n=10; no uses intervalo Wald degenerado.

**Evidencia que debes contrastar.** 1500 repeticiones; p=0,7. Cobertura i.i.d. 0,96, ingenua dependiente 0,53, por grupos 0,976. Bootstrap fila SD 0,03412 vs por grupo 0,10785. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · Laboratorio integrador: de la selección estadística a una entrega auditable

[Capítulo](https://iaparagentecuriosa.com/fasciculo-18/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb) · 50 celdas

**Pregunta.** Ejecuta validate y examina recibo antes de score.

**Evidencia que debes contrastar.** Entrena ocho clasificadores en 600 casos sintéticos, val 240, selecciona por log-loss; congela recibo, comprueba reconstrucción y abre test separado de 300. Elegido logistic:0.1, log-loss 0,522966 vs constante 0,693658; exactitud 0,74333, grupos 0,77333/0,71333, 150 cada uno. Puerta simulada pasa. Los valores exactos y controles se conservan en output/metrics.json; la figura se genera desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Evaluación por fases.** Validación, congelación del recibo y prueba posterior.

<a name="facsimil-19"></a>

## Facsímil 19 · Aprendizaje probabilístico e inferencia bayesiana

### C01 · Dos formas de modelar: generativos y discriminativos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2019/01-generativos-discriminativos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/01-generativos-discriminativos.ipynb) · 45 celdas

**Pregunta.** Recalcula posterior de los cuatro patrones

**Evidencia que debes contrastar.** Ajusta NB Bernoulli y regresión logística sobre 250 filas y puntúa ambas en 1000 nuevas. Correlación condicional inducida por copia r=0,35. NB log-loss 0,502678 y Brier 0,163220; logística 0,507241 y 0,164775. Las cuatro decisiones de umbral 0,5 coinciden. No hay elección de hiperparámetros desde test; solo comparación de reglas predeclaradas. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Distribuciones conjuntas, marginales y condicionales

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2019/02-conjuntas-condicionales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/02-conjuntas-condicionales.ipynb) · 46 celdas

**Pregunta.** Calcula marginal A a mano

**Evidencia que debes contrastar.** Suma tabla de ocho estados sobre B, luego normaliza evidencia C=1. Marginales A y B 0,6, C 0,59; A=1 dado C=1 vale 0,76271186, C=1 dado A=1 vale 0,75. Control Simpson: A supera B en ambos estratos (0,8 vs 0,7; 0,2 vs 0,1), global 0,26 vs 0,64 por composición. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · Verosimilitud, MLE, identificabilidad e información de Fisher

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2019/03-verosimilitud-fisher.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/03-verosimilitud-fisher.ipynb) · 45 celdas

**Pregunta.** Deriva score Poisson y verifica MLE

**Evidencia que debes contrastar.** Diez intervalos ficticios, treinta errores. MLE Poisson λ=3, score cero, Fisher observado 3,3333 en óptimo. Parametrización redundante b1+b2 produce autovalores 0 y 60, direcciones tangenciales con misma distribución. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · Familias exponenciales y estadísticos suficientes

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2019/04-exponenciales-suficiencia.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/04-exponenciales-suficiencia.ipynb) · 45 celdas

**Pregunta.** Reordena secuencia y verifica verosimilitud

**Evidencia que debes contrastar.** Dos secuencias Bernoulli de seis etiquetas con tres éxitos tienen misma log-verosimilitud para todo parámetro natural. La curva de log-partición softplus, gradiente sigmoide y Hessiana muestran momentos del estadístico. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Prior, posterior y estimación MAP

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2019/05-prior-map.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/05-prior-map.ipynb) · 45 celdas

**Pregunta.** Contrasta tres priors para 2/3 aciertos

**Evidencia que debes contrastar.** Con dos aciertos de tres, priors Beta(1,1), Beta(2,8), Beta(8,2) dan posteriores Beta(3,2), Beta(4,9), Beta(10,3); medias 0,6, 0,307692 y 0,769231; MAP 0,666667, 0,272727 y 0,818182. Se contrastan densidades e intervalos. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Conjugación y distribución predictiva posterior

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2019/06-conjugacion-predictiva.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/06-conjugacion-predictiva.ipynb) · 48 celdas

**Pregunta.** Verifica media y varianza beta-binomial

**Evidencia que debes contrastar.** Prior Beta(2,3) y 4/5: posterior Beta(6,4). Para ocho futuros éxitos, media4,8, varianza integrada3,141818 frente plug-in1,92. Normal-normal prior N(0,4), n4 media1,5 y ruido1: posterior media1,411765,varianza0,235294; predictiva varianza1,235294. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Regresión y clasificación bayesianas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2019/07-regresion-bayesiana.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/07-regresion-bayesiana.ipynb) · 44 celdas

**Pregunta.** Recalcula precisión regresión manualmente

**Evidencia que debes contrastar.** Regresión normal con dos coeficientes: media posterior aproximadamente [0,157756;1,012798], diagonal cov [0,0315513;0,015887]. Logística escalar de 4/5, prior N(0,1): predictiva integrada 0,656247 frente modo transformado 0,663739. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · Modelos jerárquicos y partial pooling

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2019/08-jerarquicos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/08-jerarquicos.ipynb) · 45 celdas

**Pregunta.** Explica peso de cada grupo

**Evidencia que debes contrastar.** Grupos n=2,5,20,60, medias 2, −0,8,1,1,0,5; m=0,3 y τ=0,7 conocidos. Posteriores 1,141414, −0,481159,1,025926,0,493421; pesos locales 0,49495,0,71014,0,90741,0,96711; complete pooling MLE0,597701. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Procesos gaussianos: funciones aleatorias y kernels

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2019/09-procesos-gaussianos.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/09-procesos-gaussianos.ipynb) · 44 celdas

**Pregunta.** Recalcula media con sistema lineal

**Evidencia que debes contrastar.** GP RBF, cinco observaciones, longitud0,9 y desviación de ruido0,15: SD latente media en malla 0,36657; con ruido ×3,0,53137. Cholesky y covarianza posterior contrastados. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Variables latentes y mezclas gaussianas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2019/10-latentes-gmm.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/10-latentes-gmm.ipynb) · 44 celdas

**Pregunta.** Calcula densidad y responsabilidad en x=0

**Evidencia que debes contrastar.** GMM conocida: pesos0,65/0,35, medias−1,5/2, sigma0,7/1,1. Media marginal−0,275. Responsabilidad componente 0 en x=0 ≈0,6054; x=1≈0,00744. Permutar etiquetas conserva marginal. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · EM: optimizar modelos de datos incompletos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2019/11-em.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/11-em.ipynb) · 45 celdas

**Pregunta.** Demuestra aumento por Jensen

**Evidencia que debes contrastar.** GMM con 280 valores y 45 iteraciones. Inicio separado obtiene log-likelihood −439,39896, simétrico −531,7293. Medias ajustadas −1,493533 y1,509360, pesos0,601442/0,398558. Piso sigma0,15 restringe M-step. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Redes bayesianas, campos de Markov y grafos de factores

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2019/12-redes-factores.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/12-redes-factores.ipynb) · 44 celdas

**Pregunta.** Calcula conjunta de cadena DAG

**Evidencia que debes contrastar.** DAG A→B→C, CPT positivas; posterior P(A=1|C=1)=0,6030928. Residual marginal de factorización 0,1176, condicionado a B cerca de 1e-16. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · Inferencia exacta: eliminación de variables y junction trees

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2019/13-eliminacion-exacta.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/13-eliminacion-exacta.ipynb) · 44 celdas

**Pregunta.** Compara eliminación hoja-centro

**Evidencia que debes contrastar.** Estrella con cuatro hojas, L0=1 observada, consulta L3. Enumeración y ambos órdenes producen0,5580645. Pico de tabla producto: hojas primero4 celdas, centro primero16, enumeración16 estados ocultos+consulta. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · Belief propagation: mensajes exactos y aproximados

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2019/14-belief-propagation.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/14-belief-propagation.ipynb) · 44 celdas

**Pregunta.** Contrasta cadena con enumeración exacta

**Evidencia que debes contrastar.** Ising de tres variables, campos [0,4;−0,2;0,7], J1,2, 40 pasos damping0,5. Cadena BP error máximo frente exacta ≈6,37e−12; triángulo ≈0,12565 pese residual pequeño. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Modelos ocultos de Markov: forward-backward y Viterbi

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2019/15-hmm.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/15-hmm.ipynb) · 45 celdas

**Pregunta.** Enumera las 64 trayectorias

**Evidencia que debes contrastar.** HMM con seis observaciones001101. Forward log-evidencia −4,745933, suavizado verificado por enumeración de64 caminos, Viterbi001111. Control 000001: Viterbi000000 vs modos marginales000001. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Modelos de espacio de estados, Kalman y partículas

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2019/16-kalman-particulas.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/16-kalman-particulas.ipynb) · 44 celdas

**Pregunta.** Deriva actualización escalar

**Evidencia que debes contrastar.** Serie lineal gaussiana T30, F0,85 Q0,2 R0,6. Kalman MSE latente≈0,243785; PF800≈0,253810. Error cuadrático vs media de Kalman0,00036188 (800) frente0,009977 (30). ESS de pesos antes de remuestreo ≈128 a742. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Monte Carlo, importancia y reducción de varianza

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2019/17-monte-carlo.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/17-monte-carlo.ipynb) · 44 celdas

**Pregunta.** Estima cola rara directa e importancia

**Evidencia que debes contrastar.** Cola normal x>3,5 exacta0,000232629; 180 réplicas n2000: directo media0,000219444 SD0,000354197, importancia media0,000232474 SD0,000010107. Integral exp(U): SD directa0,0112753, antitética0,001891, control fijo0,004882. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · MCMC: Metropolis y Gibbs

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2019/18-mcmc.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/18-mcmc.ipynb) · 44 celdas

**Pregunta.** Deriva aceptación para propuesta asimétrica

**Evidencia que debes contrastar.** Gaussiana bivariante rho0,9, cuatro cadenas burn300 draws1300. Random walk acepta≈0,5131 y cov offdiag0,87809; Gibbs0,89173. Control paso1e-4 split Rhat clásico≈1777,56; diagnóstico aproximado y media pooled engañosa. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C19 · HMC, NUTS y diagnóstico de convergencia

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-19) · [Cuaderno](../Facs%C3%ADmil%2019/19-hmc-nuts.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/19-hmc-nuts.ipynb) · 44 celdas

**Pregunta.** Verifica reversibilidad leapfrog

**Evidencia que debes contrastar.** HMC manual rho0,8, paso0,2 L9, aceptación≈0,987, cov0,81492. Paso1,3 aceptación0 y 2400 alertas manuales de energía >100. NUTS real PyMC6.5.1: Rhat rank max≈1,00853, ESS bulk/tail min≈308/312, divergencias0, cov0,83791. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `pymc==6.5.1`, `arviz==1.4.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C20 · Inferencia variacional y amortizada

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-20) · [Cuaderno](../Facs%C3%ADmil%2019/20-variacional.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/20-variacional.ipynb) · 44 celdas

**Pregunta.** Deriva varianza mean-field

**Evidencia que debes contrastar.** Gaussiana rho0,9: VI mean-field varianza marginal0,19 frente verdadera1; KL baja de40,8304 a0,8303666, centro próximo0. Amortización escalar con n1/3/10, coeficiente común≈0,802301 frente exactos0,5/0,75/0,90909; exceso KL medio≈0,075241. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C21 · Programación probabilística, comprobaciones predictivas y SBC

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-21) · [Cuaderno](../Facs%C3%ADmil%2019/21-ppl-sbc.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/21-ppl-sbc.ipynb) · 44 celdas

**Pregunta.** Compara PyMC con Beta exacta

**Evidencia que debes contrastar.** PyMC Beta(2,3)+8/12: exacta Beta(10,7), media0,588235; muestreo0,584509. Prior/predictiva medias4,87/7,01; divergencias0, Rhat1,00566, ESS≈708. SBC exacto: 500 réplicas×20 draws, rank medio10,216; control +0,2 rank1,898. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `pymc==6.5.1`, `arviz==1.4.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C22 · Laboratorio integrador: fiabilidad jerárquica de sistemas de IA

[Capítulo](https://iaparagentecuriosa.com/fasciculo-19/#capitulo-22) · [Cuaderno](../Facs%C3%ADmil%2019/22-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/22-laboratorio-integrador.ipynb) · 50 celdas

**Pregunta.** Inspecciona evidencia exacta y posterior hiperprior

**Evidencia que debes contrastar.** Jerarquía de ocho tareas, train65, val64, test144. Exacta mezcla de12 estados. Validación: Gibbs log-loss0,574443, VI0,574867; ambos gates pasan, elegido Gibbs. Anchos 90% exacta0,38802/Gibbs0,38745/VI0,31932. Test solo Gibbs y exacta: log-loss0,614755/0,615312; Brier0,212621/0,212832, gate pasa. Cobertura descriptiva8/8 en ambos, no calibración. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `arviz==1.4.0`.

**Evaluación por fases.** Validación, congelación del recibo y prueba posterior.

<a name="facsimil-20"></a>

## Facsímil 20 · Inferencia causal y diseño experimental aplicado a IA

### C01 · Predecir no es intervenir: asociación, composición y causalidad

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-01) · [Cuaderno](../Facs%C3%ADmil%2020/01-predecir-intervenir.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/01-predecir-intervenir.ipynb) · 42 celdas

**Pregunta.** Reconstruye tasas agregadas y estratificadas a mano

**Evidencia que debes contrastar.** El efecto agregado observado es −.30; con pesos comunes .5/.5 la diferencia estandarizada es +.10. Contrasta los denominadores y el control con asignación balanceada. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C02 · Resultados potenciales: ATE, ATT, CATE e intención de tratar

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-02) · [Cuaderno](../Facs%C3%ADmil%2020/02-resultados-potenciales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/02-resultados-potenciales.ipynb) · 43 celdas

**Pregunta.** Calcula ATE y ATT con cuatro filas

**Evidencia que debes contrastar.** ATE .1375, ATT .08052, CATE .07492/.22906, ITT .03573 y Wald .05713 frente a LATE finito .09770; compara proporción de ofertas/adopciones y error finito. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C03 · DAG, modelos estructurales, do y contrafactuales

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-03) · [Cuaderno](../Facs%C3%ADmil%2020/03-dag-scm-do.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/03-dag-scm-do.ipynb) · 43 celdas

**Pregunta.** Deduce pendiente observada del SCM

**Evidencia que debes contrastar.** SCM: pendiente observada 3.5067, ajuste 1.9882, causal 2; contraste pareado de ruido y variante sin confusión. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C04 · d-separación, backdoor, mediadores y colliders

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-04) · [Cuaderno](../Facs%C3%ADmil%2020/04-dseparacion-ajuste.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/04-dseparacion-ajuste.ipynb) · 43 celdas

**Pregunta.** Dibuja los caminos abiertos del ejemplo

**Evidencia que debes contrastar.** Ajuste suficiente 1.518, ajuste con collider .507, crudo 2.516; modelo de mediación: total 3.112, directo ajustado 1.499. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C05 · Identificación: consistencia, intercambiabilidad, positividad e interferencia

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-05) · [Cuaderno](../Facs%C3%ADmil%2020/05-identificacion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/05-identificacion.ipynb) · 44 celdas

**Pregunta.** Calcula denominadores de las cuatro celdas

**Evidencia que debes contrastar.** Celdas [[4014,948],[263,4775]], efecto std .15052 frente a .15. Al fijar p(acción=1|X=1) en uno se rechaza estimación de ATE total. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C06 · Diseño experimental y aleatorización: bloqueo y balance

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-06) · [Cuaderno](../Facs%C3%ADmil%2020/06-aleatorizacion.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/06-aleatorizacion.ipynb) · 43 celdas

**Pregunta.** Calcula estimación en una asignación

**Evidencia que debes contrastar.** 600 asignaciones de 200 potenciales fijos: media simple .28480, bloqueada .30291, SD .22501/.12844; asignación por resultado base 3.07813. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C07 · Tamaño muestral, potencia, MDE e incertidumbre del experimento

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-07) · [Cuaderno](../Facs%C3%ADmil%2020/07-potencia.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/07-potencia.ipynb) · 42 celdas

**Pregunta.** Planifica n para efecto de cuatro puntos y potencia 80%

**Evidencia que debes contrastar.** 1200 réplicas binomiales por n: potencia empírica .1367,.2525,.4933,.8283; referencia normal .1305,.2560,.4534,.8301 y nula cerca de .05. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C08 · A/B testing de IA: unidad, métricas, guardrails, SRM y peeking

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-08) · [Cuaderno](../Facs%C3%ADmil%2020/08-ab-testing.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/08-ab-testing.ipynb) · 43 celdas

**Pregunta.** Compara error estándar por usuario y sesión

**Evidencia que debes contrastar.** 4000 usuarios, cuatro sesiones: SE .04484 vs .02259 inválido, SRM original p=.09374 vs pérdida p≈3.7e−21; peeking .15571 vs final .04714. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C09 · Diseños factoriales, clústeres y experimentos switchback

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-09) · [Cuaderno](../Facs%C3%ADmil%2020/09-factoriales-cluster.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/09-factoriales-cluster.ipynb) · 42 celdas

**Pregunta.** Calcula interacción del diseño 2×2

**Evidencia que debes contrastar.** Factorial: coeficientes .21057,.35325,.57204; clúster SE .26925 vs .06670 ingenuo; switchback alternante .10 frente a inmediato .40 por arrastre. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C10 · Ajuste por regresión, estandarización y g-fórmula

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-10) · [Cuaderno](../Facs%C3%ADmil%2020/10-gformula.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/10-gformula.ipynb) · 42 celdas

**Pregunta.** Reconstruye medias potenciales por regresión

**Evidencia que debes contrastar.** Crudo 1.84008, g-fórmula ATE .48989 vs verdad .49690; ATT .63558 vs .65927. Modelo sin interacción coincide aproximadamente con ATE por ponderación. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C11 · Propensity score, overlap y diagnóstico del diseño observacional

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-11) · [Cuaderno](../Facs%C3%ADmil%2020/11-propensity.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/11-propensity.ipynb) · 42 celdas

**Pregunta.** Ajusta propensity por logística

**Evidencia que debes contrastar.** 7000 unidades, e ajustada: pendiente 2.76815, MAE propensity .001886, peso máximo 389.42, ESS 554.53; recorte conserva 56.43% y ESS 2658.68. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C12 · Matching y ponderación: de comparables a poblaciones objetivo

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-12) · [Cuaderno](../Facs%C3%ADmil%2020/12-matching-weighting.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/12-matching-weighting.ipynb) · 42 celdas

**Pregunta.** Rastrea cuántos controles se reutilizan

**Evidencia que debes contrastar.** 1948/1956 tratados con pareja; 1165 reutilizaciones. Crudo 2.14913, matching .59584 y Hájek .63273 frente a efecto constante .6; balance raw 1.04737→.02003/.04032. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C13 · AIPW, doble robustez, cross-fitting y double machine learning

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-13) · [Cuaderno](../Facs%C3%ADmil%2020/13-aipw-dml.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/13-aipw-dml.ipynb) · 42 celdas

**Pregunta.** Deriva esperanza condicional del score

**Evidencia que debes contrastar.** 5 folds de 1000, plug-in .40665, AIPW .47668 vs verdad .49975; intervalo de score aproximado [.43007,.52330]. Controles e correcta .44202, m correcta .50133, ambas mal .33368. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C14 · Heterogeneidad, uplift y causal forests: aprender a quién ayudar

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-14) · [Cuaderno](../Facs%C3%ADmil%2020/14-uplift-heterogeneidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/14-uplift-heterogeneidad.ipynb) · 42 celdas

**Pregunta.** Compara ranking de riesgo y de beneficio

**Evidencia que debes contrastar.** 4000 train /1800 validación, PEHE simulado .04430, beneficio al tratar 30%: uplift .12501, riesgo .02291, oráculo .12606, invertido −.06048. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C15 · Variables instrumentales, cumplimiento y LATE

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-15) · [Cuaderno](../Facs%C3%ADmil%2020/15-instrumentales.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/15-instrumentales.ipynb) · 42 celdas

**Pregunta.** Calcula Wald y LATE simulado

**Evidencia que debes contrastar.** Primera etapa .54651, forma reducida .22147 y Wald .40524 frente a LATE .39602; romper exclusión añade .54894 al cociente. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C16 · Regresión discontinua: una decisión en el umbral

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-16) · [Cuaderno](../Facs%C3%ADmil%2020/16-discontinuidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/16-discontinuidad.ipynb) · 42 celdas

**Pregunta.** Calcula salto en regresión local

**Evidencia que debes contrastar.** RD local estimada para h .12/.25/.5/1: .41879/.41494/.41463/.40523. Añadir salto ajeno de .5 da .91494. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C17 · Diferencias en diferencias y event study

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-17) · [Cuaderno](../Facs%C3%ADmil%2020/17-diferencias-diferencias.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/17-diferencias-diferencias.ipynb) · 42 celdas

**Pregunta.** Calcula DiD dos por dos

**Evidencia que debes contrastar.** DiD .61269 frente a .6; tendencia diferencial .15t sesga +.75 y da 1.36269. Event study relativo al periodo −1 refleja amenaza pre. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C18 · Control sintético: reconstruir un contrafactual agregado

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-18) · [Cuaderno](../Facs%C3%ADmil%2020/18-control-sintetico.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/18-control-sintetico.ipynb) · 42 celdas

**Pregunta.** Calcula pesos y residuo pre

**Evidencia que debes contrastar.** Simplex exacto: pre RMSE 4.03e−7, efecto .400008. Pequeño ruido pre RMSE .01372 pero efecto .49724; contagio de donante efecto .150008. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C19 · Mediación causal y frontdoor: mecanismos con supuestos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-19) · [Cuaderno](../Facs%C3%ADmil%2020/19-mediacion-frontdoor.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/19-mediacion-frontdoor.ipynb) · 42 celdas

**Pregunta.** Enumera tabla conjunta con U oculto

**Evidencia que debes contrastar.** Conjunta exacta masa 1; medios interventional .385/.565 recuperados por frontdoor; crudo .2275/.7225. Otro SCM lineal: directo .25, indirecto .24, total .49. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C20 · Causalidad longitudinal: confusores temporales y g-methods

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-20) · [Cuaderno](../Facs%C3%ADmil%2020/20-longitudinal.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/20-longitudinal.ipynb) · 43 celdas

**Pregunta.** Enumera cuatro regímenes estáticos

**Evidencia que debes contrastar.** 20.000 unidades, valor regímenes 00/01/10/11 por g-formula .15797/.66179/1.04528/1.54370, IPW similar, crudos distintos. Ajuste A0=.40196 directo, total .88. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C21 · Sensibilidad a confusión no medida, placebos y controles negativos

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-21) · [Cuaderno](../Facs%C3%ADmil%2020/21-sensibilidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/21-sensibilidad.ipynb) · 42 celdas

**Pregunta.** Deriva descomposición OVB

**Evidencia que debes contrastar.** Causa U omitida: efecto observado .79704, oráculo .42111, delta .48085, negativo .38304. Con gamma .8 corrección .41236. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C22 · Transportabilidad, cambio de población e interferencia

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-22) · [Cuaderno](../Facs%C3%ADmil%2020/22-transportabilidad.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/22-transportabilidad.ipynb) · 42 celdas

**Pregunta.** Repondera CATE a composición destino

**Evidencia que debes contrastar.** CATE fuente .05128/.25210; ATE fuente .09145 y destino .21193 vs .21. En anillo, directo .29918, exposición .39913, contraste todos vs ninguno .69831. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C23 · Evaluación off-policy y asignación causal con costes

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-23) · [Cuaderno](../Facs%C3%ADmil%2020/23-off-policy.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/23-off-policy.ipynb) · 43 celdas

**Pregunta.** Calcula IPS y DR de cuatro filas

**Evidencia que debes contrastar.** 16.000 contextos: valor política .62266 real, IPS .62003, SNIPS .62238, DR .62212; logging incorrecto y m=0 da .88916. ESS 10218. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes.

### C24 · Laboratorio integrador: decisión causal auditable para un sistema de IA

[Capítulo](https://iaparagentecuriosa.com/fasciculo-20/#capitulo-24) · [Cuaderno](../Facs%C3%ADmil%2020/24-laboratorio-integrador.ipynb) · [Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2020/24-laboratorio-integrador.ipynb) · 49 celdas

**Pregunta.** Formula estimando de beneficio neto de routing

**Evidencia que debes contrastar.** 1797 imágenes históricas UCI transformadas a atributos, no benchmark clasificador; 897/450/450. Risk congelada en validación. Test base DR .39309, candidata .51207, ganancia .11898 [ .05881,.17915 ] normal descriptivo; verdad simulada .10080, cupo 180/450, deploy_authorized=false. Los valores exactos y controles se conservan en output/metrics.json; las figuras se generan desde ese archivo.

**Entorno del kit.** `numpy==2.5.5`, `scipy==1.18.1`.

**Evaluación por fases.** Validación, congelación del recibo y prueba posterior.
