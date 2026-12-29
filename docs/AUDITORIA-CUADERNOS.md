# Auditoría pedagógica y Run All · 29 de diciembre de 2026

> Auditoría histórica anterior. La ruta de instalación que aquí se validó fue sustituida por el recorrido **sin instalación** descrito en [la auditoría actual](AUDITORIA-COLAB-SIN-INSTALACION.md). Se preserva el registro de lo que se probó entonces.

Esta auditoría distingue contenido didáctico, ejecución y evidencia. Revisamos los 176 cuadernos: el cero, 34 de la edición 1.1 y 141 autónomos de F13–F20. Los 175 cuadernos que enlaza el libro coinciden byte a byte con los del repositorio y las descargas web.

## Qué cambió y por qué

- Los 35 legados ya tenían explicación extensa, objetivos, ejemplos ejecutables, ejercicios con pistas, errores frecuentes y cierre. La auditoría inicial los ejecutó completos (35/35, sin errores ni avisos en esa pasada). Se conservaron lógica, cifras y ejercicios y se añadió preparación de bibliotecas ausentes donde era necesaria. Las versiones de referencia están fijadas.
- Los 141 autónomos tenían un kit técnicamente rico, pero el cuaderno se parecía demasiado a un envoltorio: texto corto y volcados de README/JSON. Ahora el desarrollo del laboratorio aparece en celdas Markdown, con concepto, hipótesis, ejemplo resuelto, evidencia, retos y entrega. Cada uno tiene un contraste editable, distinto y específico. Los ejercicios utilizan el mecanismo real del kit o sus métricas de validación cuando es viable; en integradores reservados se utilizan problemas nuevos para no reutilizar test.
- Las prácticas se ejecutan en procesos aislados, sin reemplazar contrato, datos ni informe canónico. Se verifica la huella de todos los archivos preexistentes relevantes antes/después de la práctica. Las gráficas de interacción se guardan fuera del kit. La salida de subprocess aparece en la propia celda y el error real se propaga. No se suprimen fallos ni se rellenan resultados.
- Se conservaron exactamente los 141 ZIP, sus datos, pruebas, métricas y las 352 imágenes WebP previas (incluido cuaderno cero). Se añadieron dentro de los cuadernos gráficos calculados desde informes vivos allí donde antes faltaban. Las vistas del catálogo solo actualizan la huella del archivo de notebook cuando la fuente e imagen de evidencia permanecen intactas.
- Se detectó una fragilidad de instalar bibliotecas en un kernel ya iniciado; el bootstrap ahora usa otro entorno CPU si las versiones no coinciden. El canary real F20.24 en Google Colab (Ubuntu, Python 3.13) mostró que ensurepip falla aun usando enlaces simbólicos. El bootstrap corregido crea el venv sin pip; pip del anfitrión instala y comprueba explícitamente el intérprete objetivo mediante --python. No requiere ensurepip, apt, sudo ni reiniciar kernel. El runtime anfitrión debe tener pip 22.3 o posterior. Además, la extracción utiliza una carpeta interna con el nombre canónico cNN-slug: así la identidad de capítulo no depende del nombre temporal de Colab. Las figuras F17–F20 comprueban pie y prefijos IDs únicos en la salida recién generada; los 80 kits que leían ROOT.name ya no confunden número de fascículo y capítulo. Se eliminó el retorno de CompletedProcess, que duplicaba la salida visible; el error se sigue propagando.

## Ejecución verificada

Los cuadernos publicados se distribuyen sin resultados guardados. Se leyó cada archivo completo y se ejecutaron todas las celdas con **nbclient/ipykernel real**, en un kernel nuevo, HOME/directorio aislados y CPU. La instalación ya resuelta se probó con PIP_NO_INDEX y modo offline de Hugging Face/Transformers; no se heredaron tokens. Se preparó el vocabulario oficial de tiktoken para F04.01 (sin API). No se emplearon credenciales, GPU ni llamadas a modelos propietarios. El canary alojado de F20.24 en Google Compute Engine CPU/Python 3.13.18, sobre la variante manual de corrección aplicada antes de esta revisión final, completó 11 celdas, 7 pruebas del kit y cuatro SVG, sin error; al editar cupo de .6 a .8 en la práctica se observaron nuevas asignaciones y utilidad .75 a .77. Esto valida el mecanismo de bootstrap en Colab, no sustituye la comprobación del commit final publicado.

La prueba es una ejecución local Jupyter, equivalente técnica a «Ejecutar todas», no una afirmación de ejecución en el servicio de Google. Las [notas oficiales de Colab](https://colab.research.google.com/notebooks/relnotes.ipynb) de 16/09/2026 declaran Python 3.13.15 y Ubuntu 24.04; la prueba en Mac usa Python 3.13.18, y mantiene 3.12.12 como referencia previa. Los trabajos CI de Ubuntu verifican ambas versiones y la rama de bootstrap 3.13 (pendientes de su ejecución remota para esta revisión). El [inventario oficial del backend](https://github.com/googlecolab/backend-info) aclara que sus paquetes publicados no garantizan la configuración exacta de cada sesión.

| Python local | Cuadernos | Celdas de código ejecutadas | Figuras visibles | Cuadernos con avisos |
| --- | ---: | ---: | ---: | ---: |
| 3.12 | 176/176 | 1882 | 331 | 3 |
| 3.13 | 176/176 | 1882 | 331 | 4 |

Los avisos se registran, no se silencian:
- Python 3.12: EstimationWarning ×2, FutureWarning ×30.
- Python 3.13: EstimationWarning ×2, DeprecationWarning ×1, FutureWarning ×30.

Las advertencias de inicialización no estacionaria/invertible de Statsmodels no equivalen a una optimización fallida; se explican en F14.05. Scikit-learn 1.10.0 avisa de la futura retirada de C en LogisticRegression (alpha=1/C equivalente); se explica en F18, y se mantiene el ZIP original. Los diagnósticos de convergencia MCMC no se convierten en garantía. En Python 3.13 se registró además una DeprecationWarning durante la importación de una prueba de CP-SAT (inversión bit a bit de bool, prevista para retirarse en Python 3.16); no se ocultó ni se produjo error.

La ruta por defecto de Chronos-Bolt Mini en F14.08/11/12 recalcula resultados desde evidencia archivada; la inferencia con pesos reales requiere descarga opcional, nunca se ejecuta una API de pago. Los integradores conservan su freeze y no hacen nueva selección a partir de test.

### Arranque desde un kernel sin bibliotecas científicas

Pruebas representativas de instalación real, además de todas las ejecuciones en entornos resueltos. El tiempo incluye descarga/instalación y cálculo; no es una promesa de rendimiento de Colab. Las siete pruebas autónomas se ejecutan en Python 3.13 sin paquetes científicos, con una fixture que bloquea venv.EnvBuilder._setup_pip y comprueba que las distribuciones instaladas en el kernel anfitrión permanecen idénticas. La fila del legado F04.01 prueba instalación de bibliotecas ausentes en el kernel; no usa esa ruta aislada.

| Python | Cuaderno | Estado | Segundos | ensurepip bloqueado / host intacto |
| --- | --- | --- | ---: | --- |
| 3.13 | Facsímil 13/03-micro-transformer.ipynb | OK | 68.6 | sí |
| 3.13 | Facsímil 14/05-modelos-clasicos.ipynb | OK | 59.3 | sí |
| 3.13 | Facsímil 16/03-centralidad-comunidades.ipynb | OK | 15.3 | sí |
| 3.13 | Facsímil 17/08-cp-sat.ipynb | OK | 35.0 | sí |
| 3.13 | Facsímil 18/07-logistica.ipynb | OK | 38.1 | sí |
| 3.13 | Facsímil 19/19-hmc-nuts.ipynb | OK | 69.3 | sí |
| 3.13 | Facsímil 20/24-laboratorio-integrador.ipynb | OK | 9.9 | sí |
| 3.13 | Facsímil 04/01-tokens-contexto-coste.ipynb | OK | 31.8 | no aplica |

## Densidad y contenido

Los datos de las 35 ejecuciones legadas se conservan de la revisión inicial, porque sus bytes no cambiaron al corregir el bootstrap de los 141 autónomos. Las palabras cuentan texto visible de Markdown (sin bloques de código ni Base64), no el tamaño del ZIP. Es un indicador de cribado, no una calificación de calidad. La calidad también exige objetivos, explicación de hipótesis/resultado, ejercicio con parámetros y límites.

- Palabras Markdown: 116,542 → 446,438.
- Celdas de texto: 2107 → 4418; celdas de código: 1677 → 1882.
- Control estático de 176/176: celdas limpias, sintaxis Python, sin input interactivo, objetivos y ejercicios, práctica autónoma compilada e interpretación, entrega y límites. Longitud mínima como alarma contra regresiones, no como criterio único.

| Fascículo | Cuadernos | Palabras medianas antes | Después | Mínimo–máximo final |
| --- | ---: | ---: | ---: | ---: |
| Cero | 1 | 1532 | 1532 | 1532–1532 |
| F01 | 3 | 1672 | 1733 | 1668–2511 |
| F02 | 4 | 2689 | 2750 | 2325–3300 |
| F03 | 4 | 2336.5 | 2397.5 | 2051–2640 |
| F04 | 2 | 2185 | 2244.5 | 2190–2299 |
| F05 | 3 | 2238 | 2281 | 2238–2713 |
| F06 | 2 | 2054 | 2115 | 2045–2185 |
| F07 | 2 | 2058.5 | 2119.5 | 2018–2221 |
| F08 | 2 | 1830 | 1891 | 1656–2126 |
| F09 | 2 | 2077.5 | 2108 | 2107–2109 |
| F10 | 2 | 2160 | 2221 | 2211–2231 |
| F11 | 2 | 1942.5 | 2003.5 | 1960–2047 |
| F12 | 6 | 2558 | 2619 | 1986–2949 |
| F13 | 8 | 443 | 1629.5 | 1521–1776 |
| F14 | 12 | 380 | 1898.5 | 1820–2137 |
| F15 | 19 | 316 | 2067 | 1699–3284 |
| F16 | 20 | 303.5 | 1996 | 1791–3128 |
| F17 | 18 | 188.5 | 4479.5 | 1224–5409 |
| F18 | 18 | 231.5 | 3197.5 | 2778–4638 |
| F19 | 22 | 226.5 | 2517 | 2206–3729 |
| F20 | 24 | 205 | 1922.5 | 1697–2990 |

## Resultado individual

Los segundos son de esta máquina y dependen de contención y cachés de tipografías; no comparan hardware ni eficiencia. Los avisos se recogen por clase; cero errores de ejecución. Las huellas exactas de cada notebook y los contadores están en [JSON de evidencia](auditoria-run-all-2026-12-29.json).

### Cuaderno cero

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [00-antes-de-empezar](../00-antes-de-empezar.ipynb) | 1532 → 1532 | 16 / 6 | OK · 0.7 | OK · 2.8 | 0 | — |

### Facsímil 01

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [02-red-neuronal-a-mano](../Facsímil%2001/02-red-neuronal-a-mano.ipynb) | 2450 → 2511 | 26 / 16 | OK · 36.6 | OK · 50.5 | 7 | — |
| [03-sobreajuste-en-directo](../Facsímil%2001/03-sobreajuste-en-directo.ipynb) | 1672 → 1733 | 18 / 10 | OK · 22.4 | OK · 23.4 | 7 | — |
| [04-ml-clasico-que-decide](../Facsímil%2001/04-ml-clasico-que-decide.ipynb) | 1607 → 1668 | 22 / 14 | OK · 21.2 | OK · 10.9 | 3 | — |

### Facsímil 02

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-busqueda-bfs-dfs-ucs-astar](../Facsímil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb) | 3239 → 3300 | 23 / 16 | OK · 19.8 | OK · 4.5 | 3 | — |
| [02-sudoku-como-csp](../Facsímil%2002/02-sudoku-como-csp.ipynb) | 2340 → 2401 | 23 / 20 | OK · 21.8 | OK · 11.3 | 3 | — |
| [03-planificacion-mundo-bloques](../Facsímil%2002/03-planificacion-mundo-bloques.ipynb) | 3038 → 3099 | 24 / 14 | OK · 20.8 | OK · 6.2 | 3 | — |
| [04-minimax-alfa-beta](../Facsímil%2002/04-minimax-alfa-beta.ipynb) | 2264 → 2325 | 21 / 15 | OK · 26.5 | OK · 11.6 | 2 | — |

### Facsímil 03

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-atencion-a-mano](../Facsímil%2003/01-atencion-a-mano.ipynb) | 2579 → 2640 | 25 / 14 | OK · 25.9 | OK · 5.3 | 3 | — |
| [02-sampling-temperatura-topk-topp](../Facsímil%2003/02-sampling-temperatura-topk-topp.ipynb) | 2198 → 2259 | 22 / 15 | OK · 23.4 | OK · 5.5 | 2 | — |
| [03-cuantizacion-que-se-pierde](../Facsímil%2003/03-cuantizacion-que-se-pierde.ipynb) | 1990 → 2051 | 20 / 15 | OK · 23.3 | OK · 6.0 | 2 | — |
| [04-mini-gpt-desde-cero](../Facsímil%2003/04-mini-gpt-desde-cero.ipynb) | 2475 → 2536 | 20 / 17 | OK · 253.8 | OK · 236.3 | 4 | — |

### Facsímil 04

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-tokens-contexto-coste](../Facsímil%2004/01-tokens-contexto-coste.ipynb) | 2132 → 2190 | 21 / 15 | OK · 22.8 | OK · 6.1 | 2 | — |
| [05-salidas-estructuradas](../Facsímil%2004/05-salidas-estructuradas.ipynb) | 2238 → 2299 | 22 / 13 | OK · 1.2 | OK · 4.0 | 0 | — |

### Facsímil 05

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-agente-react-minimo](../Facsímil%2005/01-agente-react-minimo.ipynb) | 2238 → 2238 | 21 / 12 | OK · 1.2 | OK · 2.8 | 0 | — |
| [03-function-calling-contratos](../Facsímil%2005/03-function-calling-contratos.ipynb) | 2220 → 2281 | 24 / 12 | OK · 1.1 | OK · 3.3 | 0 | — |
| [11-bucle-verificador](../Facsímil%2005/11-bucle-verificador.ipynb) | 2652 → 2713 | 23 / 17 | OK · 41.8 | OK · 13.1 | 4 | — |

### Facsímil 06

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-observabilidad-servicio](../Facsímil%2006/01-observabilidad-servicio.ipynb) | 2124 → 2185 | 20 / 16 | OK · 35.2 | OK · 6.1 | 2 | — |
| [02-routing-fallback-presupuesto](../Facsímil%2006/02-routing-fallback-presupuesto.ipynb) | 1984 → 2045 | 18 / 13 | OK · 28.4 | OK · 5.7 | 1 | — |

### Facsímil 07

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [02-coste-error-umbral](../Facsímil%2007/02-coste-error-umbral.ipynb) | 2160 → 2221 | 20 / 15 | OK · 35.7 | OK · 11.2 | 2 | — |
| [05-calibracion-probabilidades](../Facsímil%2007/05-calibracion-probabilidades.ipynb) | 1957 → 2018 | 20 / 14 | OK · 32.6 | OK · 9.0 | 3 | — |

### Facsímil 08

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [02-leakage-como-te-enganas](../Facsímil%2008/02-leakage-como-te-enganas.ipynb) | 2065 → 2126 | 20 / 13 | OK · 4.9 | OK · 6.1 | 0 | — |
| [05-slices-sesgo-el-promedio-miente](../Facsímil%2008/05-slices-sesgo-el-promedio-miente.ipynb) | 1595 → 1656 | 17 / 11 | OK · 3.7 | OK · 5.5 | 0 | — |

### Facsímil 09

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [02-minimizar-anonimizar-pii](../Facsímil%2009/02-minimizar-anonimizar-pii.ipynb) | 2046 → 2107 | 18 / 14 | OK · 1.2 | OK · 1.6 | 0 | — |
| [03-inyeccion-de-prompt](../Facsímil%2009/03-inyeccion-de-prompt.ipynb) | 2109 → 2109 | 18 / 13 | OK · 0.8 | OK · 1.6 | 0 | — |

### Facsímil 10

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-mdp-gridworld-bellman](../Facsímil%2010/01-mdp-gridworld-bellman.ipynb) | 2170 → 2231 | 19 / 14 | OK · 51.8 | OK · 4.0 | 2 | — |
| [03-bandits-explorar-explotar](../Facsímil%2010/03-bandits-explorar-explotar.ipynb) | 2150 → 2211 | 19 / 13 | OK · 69.0 | OK · 16.0 | 7 | — |

### Facsímil 11

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [02-de-pixeles-a-patches](../Facsímil%2011/02-de-pixeles-a-patches.ipynb) | 1986 → 2047 | 20 / 14 | OK · 49.0 | OK · 4.1 | 7 | — |
| [03-buscar-imagenes-por-contenido](../Facsímil%2011/03-buscar-imagenes-por-contenido.ipynb) | 1899 → 1960 | 19 / 13 | OK · 57.4 | OK · 3.8 | 6 | — |

### Facsímil 12

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-logica-y-resolucion](../Facsímil%2012/01-logica-y-resolucion.ipynb) | 2758 → 2819 | 19 / 25 | OK · 54.9 | OK · 4.0 | 2 | — |
| [02-bayes-y-redes-bayesianas](../Facsímil%2012/02-bayes-y-redes-bayesianas.ipynb) | 1925 → 1986 | 22 / 18 | OK · 31.7 | OK · 7.1 | 3 | — |
| [03-logica-difusa](../Facsímil%2012/03-logica-difusa.ipynb) | 2358 → 2419 | 22 / 14 | OK · 30.7 | OK · 4.0 | 6 | — |
| [04-encadenamiento-sistemas-expertos](../Facsímil%2012/04-encadenamiento-sistemas-expertos.ipynb) | 2804 → 2865 | 23 / 13 | OK · 30.1 | OK · 3.0 | 1 | — |
| [05-razonamiento-causal](../Facsímil%2012/05-razonamiento-causal.ipynb) | 2252 → 2313 | 23 / 16 | OK · 30.9 | OK · 4.1 | 4 | — |
| [06-razonamiento-no-monotono](../Facsímil%2012/06-razonamiento-no-monotono.ipynb) | 2888 → 2949 | 21 / 16 | OK · 30.6 | OK · 3.2 | 1 | — |

### Facsímil 13

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-contrato-experimento](../Facsímil%2013/01-contrato-experimento.ipynb) | 425 → 1603 | 18 / 9 | OK · 1.4 | OK · 2.0 | 1 | — |
| [02-tokenizador-lotes](../Facsímil%2013/02-tokenizador-lotes.ipynb) | 396 → 1656 | 18 / 9 | OK · 1.0 | OK · 1.4 | 1 | — |
| [03-micro-transformer](../Facsímil%2013/03-micro-transformer.ipynb) | 461 → 1584 | 16 / 9 | OK · 11.5 | OK · 13.6 | 1 | — |
| [04-checkpoints-reanudacion](../Facsímil%2013/04-checkpoints-reanudacion.ipynb) | 415 → 1521 | 16 / 9 | OK · 14.7 | OK · 18.8 | 1 | — |
| [05-sft-lora](../Facsímil%2013/05-sft-lora.ipynb) | 441 → 1689 | 18 / 9 | OK · 16.9 | OK · 20.3 | 1 | — |
| [06-memoria-precision-distribuido](../Facsímil%2013/06-memoria-precision-distribuido.ipynb) | 454 → 1776 | 20 / 9 | OK · 18.8 | OK · 20.8 | 1 | — |
| [07-sobreajuste-olvido-regresiones](../Facsímil%2013/07-sobreajuste-olvido-regresiones.ipynb) | 445 → 1537 | 17 / 9 | OK · 9.3 | OK · 12.4 | 1 | — |
| [08-laboratorio-integrador](../Facsímil%2013/08-laboratorio-integrador.ipynb) | 458 → 1722 | 20 / 10 | OK · 8.6 | OK · 12.2 | 1 | — |

### Facsímil 14

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-anatomia-serie](../Facsímil%2014/01-anatomia-serie.ipynb) | 383 → 2063 | 18 / 10 | OK · 1.5 | OK · 3.3 | 1 | — |
| [02-calidad-tiempo](../Facsímil%2014/02-calidad-tiempo.ipynb) | 391 → 2137 | 18 / 10 | OK · 1.4 | OK · 3.3 | 1 | — |
| [03-tendencia-estacionalidad](../Facsímil%2014/03-tendencia-estacionalidad.ipynb) | 365 → 1820 | 21 / 10 | OK · 9.7 | OK · 19.4 | 1 | — |
| [04-ventanas-fuga](../Facsímil%2014/04-ventanas-fuga.ipynb) | 381 → 1936 | 22 / 11 | OK · 1.4 | OK · 3.2 | 1 | — |
| [05-modelos-clasicos](../Facsímil%2014/05-modelos-clasicos.ipynb) | 375 → 1877 | 26 / 11 | OK · 13.0 | OK · 21.3 | 1 | EstimationWarning |
| [06-machine-learning](../Facsímil%2014/06-machine-learning.ipynb) | 379 → 1859 | 25 / 11 | OK · 6.8 | OK · 11.5 | 1 | — |
| [07-redes-neuronales](../Facsímil%2014/07-redes-neuronales.ipynb) | 370 → 1868 | 22 / 10 | OK · 58.6 | OK · 72.3 | 1 | — |
| [08-modelos-fundacionales](../Facsímil%2014/08-modelos-fundacionales.ipynb) | 455 → 1919 | 24 / 11 | OK · 3.7 | OK · 7.3 | 1 | — |
| [09-multivariante-jerarquica](../Facsímil%2014/09-multivariante-jerarquica.ipynb) | 374 → 1885 | 23 / 10 | OK · 3.8 | OK · 5.3 | 3 | — |
| [10-anomalias-regimen](../Facsímil%2014/10-anomalias-regimen.ipynb) | 376 → 1840 | 23 / 10 | OK · 2.4 | OK · 3.9 | 3 | — |
| [11-evaluacion-monitorizacion](../Facsímil%2014/11-evaluacion-monitorizacion.ipynb) | 462 → 1913 | 21 / 10 | OK · 3.0 | OK · 5.1 | 3 | — |
| [12-laboratorio-integrador](../Facsímil%2014/12-laboratorio-integrador.ipynb) | 467 → 1912 | 21 / 10 | OK · 4.5 | OK · 6.1 | 3 | — |

### Facsímil 15

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-generar-distribuciones](../Facsímil%2015/01-generar-distribuciones.ipynb) | 310 → 3146 | 20 / 9 | OK · 1.6 | OK · 1.4 | 2 | — |
| [02-datos-contrato](../Facsímil%2015/02-datos-contrato.ipynb) | 311 → 3005 | 20 / 9 | OK · 7.0 | OK · 5.5 | 2 | — |
| [03-espacios-latentes](../Facsímil%2015/03-espacios-latentes.ipynb) | 310 → 2911 | 20 / 9 | OK · 9.0 | OK · 7.0 | 2 | — |
| [04-gan-autoregresivos](../Facsímil%2015/04-gan-autoregresivos.ipynb) | 316 → 3284 | 20 / 9 | OK · 9.7 | OK · 8.8 | 2 | — |
| [05-difusion-forward](../Facsímil%2015/05-difusion-forward.ipynb) | 299 → 1978 | 21 / 9 | OK · 3.0 | OK · 2.9 | 2 | — |
| [06-denoiser-unet](../Facsímil%2015/06-denoiser-unet.ipynb) | 301 → 2083 | 21 / 9 | OK · 18.1 | OK · 16.6 | 2 | — |
| [07-sampling](../Facsímil%2015/07-sampling.ipynb) | 303 → 2066 | 21 / 9 | OK · 13.1 | OK · 12.1 | 2 | — |
| [08-condicionamiento](../Facsímil%2015/08-condicionamiento.ipynb) | 327 → 2012 | 24 / 9 | OK · 19.6 | OK · 14.9 | 1 | — |
| [09-difusion-latente](../Facsímil%2015/09-difusion-latente.ipynb) | 315 → 2050 | 24 / 9 | OK · 11.3 | OK · 8.7 | 1 | — |
| [10-dit](../Facsímil%2015/10-dit.ipynb) | 322 → 2067 | 24 / 9 | OK · 23.2 | OK · 15.3 | 1 | — |
| [11-flow-matching](../Facsímil%2015/11-flow-matching.ipynb) | 322 → 2269 | 22 / 9 | OK · 16.1 | OK · 11.3 | 2 | — |
| [12-pocos-pasos](../Facsímil%2015/12-pocos-pasos.ipynb) | 319 → 2240 | 22 / 9 | OK · 17.1 | OK · 10.0 | 2 | — |
| [13-edicion](../Facsímil%2015/13-edicion.ipynb) | 312 → 2237 | 22 / 9 | OK · 5.6 | OK · 3.5 | 2 | — |
| [14-video](../Facsímil%2015/14-video.ipynb) | 328 → 1699 | 22 / 9 | OK · 1.7 | OK · 1.2 | 2 | — |
| [15-audio](../Facsímil%2015/15-audio.ipynb) | 327 → 1711 | 22 / 9 | OK · 1.7 | OK · 1.1 | 2 | — |
| [16-generacion-3d](../Facsímil%2015/16-generacion-3d.ipynb) | 315 → 1702 | 22 / 9 | OK · 1.3 | OK · 0.9 | 2 | — |
| [17-evaluacion-produccion](../Facsímil%2015/17-evaluacion-produccion.ipynb) | 334 → 2058 | 23 / 10 | OK · 4.7 | OK · 2.7 | 1 | — |
| [18-procedencia](../Facsímil%2015/18-procedencia.ipynb) | 343 → 2039 | 22 / 9 | OK · 1.7 | OK · 1.1 | 3 | — |
| [19-laboratorio-integrador](../Facsímil%2015/19-laboratorio-integrador.ipynb) | 356 → 2168 | 22 / 10 | OK · 7.2 | OK · 4.7 | 3 | — |

### Facsímil 16

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-del-dato-al-grafo](../Facsímil%2016/01-del-dato-al-grafo.ipynb) | 300 → 1873 | 25 / 9 | OK · 1.3 | OK · 1.7 | 2 | — |
| [02-matrices-grafos](../Facsímil%2016/02-matrices-grafos.ipynb) | 289 → 1791 | 25 / 9 | OK · 1.5 | OK · 2.1 | 2 | — |
| [03-centralidad-comunidades](../Facsímil%2016/03-centralidad-comunidades.ipynb) | 287 → 1792 | 25 / 9 | OK · 2.4 | OK · 4.0 | 2 | — |
| [04-embeddings-nodos](../Facsímil%2016/04-embeddings-nodos.ipynb) | 297 → 1816 | 25 / 9 | OK · 3.6 | OK · 3.6 | 2 | — |
| [05-message-passing](../Facsímil%2016/05-message-passing.ipynb) | 275 → 2593 | 23 / 9 | OK · 6.8 | OK · 6.5 | 1 | — |
| [06-gcn](../Facsímil%2016/06-gcn.ipynb) | 285 → 2597 | 23 / 9 | OK · 6.6 | OK · 6.3 | 1 | — |
| [07-graphsage](../Facsímil%2016/07-graphsage.ipynb) | 279 → 2579 | 23 / 9 | OK · 9.1 | OK · 8.7 | 1 | — |
| [08-gat](../Facsímil%2016/08-gat.ipynb) | 291 → 2608 | 23 / 9 | OK · 7.0 | OK · 6.3 | 1 | — |
| [09-tareas-grafos](../Facsímil%2016/09-tareas-grafos.ipynb) | 315 → 1844 | 21 / 9 | OK · 6.9 | OK · 7.4 | 2 | — |
| [10-heterogeneos-temporales](../Facsímil%2016/10-heterogeneos-temporales.ipynb) | 305 → 1889 | 21 / 9 | OK · 8.4 | OK · 8.0 | 2 | — |
| [11-recomendadores](../Facsímil%2016/11-recomendadores.ipynb) | 301 → 1816 | 21 / 9 | OK · 1.6 | OK · 1.7 | 2 | — |
| [12-graph-transformers](../Facsímil%2016/12-graph-transformers.ipynb) | 319 → 1911 | 21 / 9 | OK · 10.1 | OK · 9.3 | 2 | — |
| [13-grafos-conocimiento](../Facsímil%2016/13-grafos-conocimiento.ipynb) | 306 → 3121 | 25 / 9 | OK · 8.0 | OK · 6.6 | 2 | — |
| [14-autosupervisado](../Facsímil%2016/14-autosupervisado.ipynb) | 302 → 3128 | 26 / 9 | OK · 9.3 | OK · 8.3 | 2 | — |
| [15-clasificacion-grafos](../Facsímil%2016/15-clasificacion-grafos.ipynb) | 313 → 2953 | 25 / 9 | OK · 8.3 | OK · 7.8 | 2 | — |
| [16-geometria-equivarianza](../Facsímil%2016/16-geometria-equivarianza.ipynb) | 343 → 1794 | 17 / 9 | OK · 1.6 | OK · 1.4 | 2 | — |
| [17-expresividad-limites](../Facsímil%2016/17-expresividad-limites.ipynb) | 355 → 2052 | 17 / 9 | OK · 2.0 | OK · 2.5 | 2 | — |
| [18-generacion-grafos](../Facsímil%2016/18-generacion-grafos.ipynb) | 347 → 1968 | 17 / 9 | OK · 2.1 | OK · 2.7 | 2 | — |
| [19-evaluacion-grafos](../Facsímil%2016/19-evaluacion-grafos.ipynb) | 339 → 2024 | 25 / 9 | OK · 1.7 | OK · 1.5 | 2 | — |
| [20-laboratorio-integrador](../Facsímil%2016/20-laboratorio-integrador.ipynb) | 358 → 2618 | 25 / 11 | OK · 13.5 | OK · 10.3 | 2 | — |

### Facsímil 17

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-prediccion-decision](../Facsímil%2017/01-prediccion-decision.ipynb) | 170 → 1224 | 23 / 10 | OK · 1.1 | OK · 2.1 | 1 | — |
| [02-convexidad](../Facsímil%2017/02-convexidad.ipynb) | 199 → 5409 | 33 / 10 | OK · 1.1 | OK · 2.7 | 1 | — |
| [03-gradientes](../Facsímil%2017/03-gradientes.ipynb) | 188 → 5272 | 34 / 10 | OK · 1.0 | OK · 3.1 | 1 | — |
| [04-kkt](../Facsímil%2017/04-kkt.ipynb) | 188 → 4582 | 33 / 10 | OK · 2.3 | OK · 7.1 | 1 | — |
| [05-programacion-lineal](../Facsímil%2017/05-programacion-lineal.ipynb) | 187 → 4407 | 32 / 10 | OK · 2.6 | OK · 7.0 | 1 | — |
| [06-dualidad](../Facsímil%2017/06-dualidad.ipynb) | 187 → 4300 | 32 / 10 | OK · 3.1 | OK · 6.8 | 1 | — |
| [07-entera-mixta](../Facsímil%2017/07-entera-mixta.ipynb) | 189 → 4709 | 34 / 10 | OK · 3.2 | OK · 6.7 | 1 | — |
| [08-cp-sat](../Facsímil%2017/08-cp-sat.ipynb) | 186 → 4471 | 35 / 10 | OK · 3.3 | OK · 6.9 | 1 | DeprecationWarning |
| [09-flujos](../Facsímil%2017/09-flujos.ipynb) | 189 → 4731 | 35 / 10 | OK · 2.6 | OK · 5.0 | 1 | — |
| [10-mochila](../Facsímil%2017/10-mochila.ipynb) | 191 → 4488 | 35 / 10 | OK · 1.4 | OK · 2.4 | 1 | — |
| [11-scheduling](../Facsímil%2017/11-scheduling.ipynb) | 194 → 4333 | 35 / 10 | OK · 1.4 | OK · 2.4 | 1 | — |
| [12-rutas](../Facsímil%2017/12-rutas.ipynb) | 186 → 3974 | 34 / 10 | OK · 1.3 | OK · 2.6 | 1 | — |
| [13-heuristicas](../Facsímil%2017/13-heuristicas.ipynb) | 190 → 4042 | 34 / 10 | OK · 3.1 | OK · 5.0 | 1 | — |
| [14-pareto](../Facsímil%2017/14-pareto.ipynb) | 186 → 4048 | 34 / 10 | OK · 1.4 | OK · 3.1 | 1 | — |
| [15-estocastica](../Facsímil%2017/15-estocastica.ipynb) | 188 → 4404 | 33 / 10 | OK · 1.4 | OK · 2.8 | 1 | — |
| [16-robustez](../Facsímil%2017/16-robustez.ipynb) | 194 → 4821 | 36 / 10 | OK · 1.3 | OK · 2.7 | 1 | — |
| [17-aprendizaje-decisiones](../Facsímil%2017/17-aprendizaje-decisiones.ipynb) | 198 → 4959 | 34 / 10 | OK · 1.2 | OK · 2.9 | 1 | — |
| [18-laboratorio-integrador](../Facsímil%2017/18-laboratorio-integrador.ipynb) | 243 → 4748 | 33 / 11 | OK · 1.6 | OK · 3.5 | 1 | — |

### Facsímil 18

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-seleccion](../Facsímil%2018/01-seleccion.ipynb) | 286 → 4638 | 32 / 10 | OK · 1.8 | OK · 2.4 | 1 | — |
| [02-riesgo-concentracion](../Facsímil%2018/02-riesgo-concentracion.ipynb) | 240 → 3637 | 30 / 10 | OK · 1.6 | OK · 2.2 | 1 | — |
| [03-capacidad-vc](../Facsímil%2018/03-capacidad-vc.ipynb) | 232 → 4200 | 30 / 10 | OK · 1.7 | OK · 1.8 | 1 | — |
| [04-sesgo-varianza](../Facsímil%2018/04-sesgo-varianza.ipynb) | 228 → 3212 | 30 / 10 | OK · 1.9 | OK · 2.1 | 1 | — |
| [05-regresion-lineal](../Facsímil%2018/05-regresion-lineal.ipynb) | 242 → 3217 | 30 / 10 | OK · 1.8 | OK · 1.8 | 1 | — |
| [06-regularizacion](../Facsímil%2018/06-regularizacion.ipynb) | 236 → 3340 | 30 / 10 | OK · 5.8 | OK · 5.0 | 1 | — |
| [07-logistica](../Facsímil%2018/07-logistica.ipynb) | 224 → 2958 | 30 / 10 | OK · 7.2 | OK · 6.5 | 1 | — |
| [08-vecinos](../Facsímil%2018/08-vecinos.ipynb) | 231 → 3194 | 30 / 10 | OK · 4.9 | OK · 4.9 | 1 | — |
| [09-arboles](../Facsímil%2018/09-arboles.ipynb) | 228 → 2925 | 30 / 10 | OK · 6.1 | OK · 6.8 | 1 | — |
| [10-bagging](../Facsímil%2018/10-bagging.ipynb) | 228 → 2962 | 30 / 10 | OK · 7.2 | OK · 8.2 | 1 | — |
| [11-boosting](../Facsímil%2018/11-boosting.ipynb) | 228 → 3030 | 30 / 10 | OK · 7.0 | OK · 7.7 | 1 | — |
| [12-kernels-svm](../Facsímil%2018/12-kernels-svm.ipynb) | 229 → 2836 | 29 / 10 | OK · 5.1 | OK · 5.7 | 1 | — |
| [13-clustering](../Facsímil%2018/13-clustering.ipynb) | 224 → 2853 | 29 / 10 | OK · 7.7 | OK · 6.7 | 1 | — |
| [14-pca](../Facsímil%2018/14-pca.ipynb) | 239 → 2778 | 30 / 10 | OK · 5.9 | OK · 5.2 | 1 | FutureWarning |
| [15-seleccion-modelos](../Facsímil%2018/15-seleccion-modelos.ipynb) | 235 → 3201 | 30 / 10 | OK · 3.2 | OK · 3.1 | 1 | — |
| [16-shift](../Facsímil%2018/16-shift.ipynb) | 244 → 3258 | 30 / 10 | OK · 4.5 | OK · 4.7 | 1 | — |
| [17-incertidumbre](../Facsímil%2018/17-incertidumbre.ipynb) | 221 → 3191 | 31 / 10 | OK · 1.6 | OK · 2.1 | 1 | — |
| [18-laboratorio-integrador](../Facsímil%2018/18-laboratorio-integrador.ipynb) | 293 → 4384 | 36 / 11 | OK · 8.9 | OK · 10.8 | 2 | FutureWarning |

### Facsímil 19

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-generativos-discriminativos](../Facsímil%2019/01-generativos-discriminativos.ipynb) | 279 → 3271 | 29 / 10 | OK · 4.2 | OK · 5.9 | 2 | — |
| [02-conjuntas-condicionales](../Facsímil%2019/02-conjuntas-condicionales.ipynb) | 259 → 3068 | 30 / 10 | OK · 3.0 | OK · 3.9 | 3 | — |
| [03-verosimilitud-fisher](../Facsímil%2019/03-verosimilitud-fisher.ipynb) | 229 → 2692 | 29 / 10 | OK · 3.2 | OK · 4.0 | 2 | — |
| [04-exponenciales-suficiencia](../Facsímil%2019/04-exponenciales-suficiencia.ipynb) | 242 → 2695 | 29 / 10 | OK · 3.2 | OK · 4.0 | 2 | — |
| [05-prior-map](../Facsímil%2019/05-prior-map.ipynb) | 230 → 2591 | 29 / 10 | OK · 5.4 | OK · 8.6 | 2 | — |
| [06-conjugacion-predictiva](../Facsímil%2019/06-conjugacion-predictiva.ipynb) | 227 → 2615 | 30 / 10 | OK · 5.1 | OK · 8.9 | 3 | — |
| [07-regresion-bayesiana](../Facsímil%2019/07-regresion-bayesiana.ipynb) | 222 → 2519 | 28 / 10 | OK · 4.7 | OK · 8.8 | 2 | — |
| [08-jerarquicos](../Facsímil%2019/08-jerarquicos.ipynb) | 210 → 2530 | 29 / 10 | OK · 2.6 | OK · 4.3 | 2 | — |
| [09-procesos-gaussianos](../Facsímil%2019/09-procesos-gaussianos.ipynb) | 226 → 2322 | 28 / 10 | OK · 2.7 | OK · 4.0 | 2 | — |
| [10-latentes-gmm](../Facsímil%2019/10-latentes-gmm.ipynb) | 209 → 2206 | 28 / 10 | OK · 4.7 | OK · 8.2 | 2 | — |
| [11-em](../Facsímil%2019/11-em.ipynb) | 213 → 2366 | 29 / 10 | OK · 4.8 | OK · 8.5 | 2 | — |
| [12-redes-factores](../Facsímil%2019/12-redes-factores.ipynb) | 221 → 2400 | 28 / 10 | OK · 2.6 | OK · 4.1 | 2 | — |
| [13-eliminacion-exacta](../Facsímil%2019/13-eliminacion-exacta.ipynb) | 235 → 2570 | 28 / 10 | OK · 2.6 | OK · 4.2 | 2 | — |
| [14-belief-propagation](../Facsímil%2019/14-belief-propagation.ipynb) | 217 → 2258 | 28 / 10 | OK · 3.0 | OK · 4.2 | 2 | — |
| [15-hmm](../Facsímil%2019/15-hmm.ipynb) | 213 → 2254 | 29 / 10 | OK · 2.7 | OK · 4.3 | 2 | — |
| [16-kalman-particulas](../Facsímil%2019/16-kalman-particulas.ipynb) | 230 → 2251 | 28 / 10 | OK · 2.9 | OK · 4.0 | 2 | — |
| [17-monte-carlo](../Facsímil%2019/17-monte-carlo.ipynb) | 225 → 2346 | 28 / 10 | OK · 5.4 | OK · 7.1 | 2 | — |
| [18-mcmc](../Facsímil%2019/18-mcmc.ipynb) | 221 → 2343 | 28 / 10 | OK · 3.7 | OK · 3.9 | 2 | — |
| [19-hmc-nuts](../Facsímil%2019/19-hmc-nuts.ipynb) | 229 → 2534 | 28 / 10 | OK · 15.1 | OK · 22.0 | 3 | — |
| [20-variacional](../Facsímil%2019/20-variacional.ipynb) | 227 → 2515 | 28 / 10 | OK · 2.6 | OK · 3.4 | 3 | — |
| [21-ppl-sbc](../Facsímil%2019/21-ppl-sbc.ipynb) | 222 → 2508 | 28 / 10 | OK · 15.1 | OK · 23.6 | 3 | — |
| [22-laboratorio-integrador](../Facsímil%2019/22-laboratorio-integrador.ipynb) | 320 → 3729 | 33 / 11 | OK · 10.8 | OK · 17.8 | 5 | — |

### Facsímil 20

| Cuaderno | Palabras antes → después | Celdas texto / código | 3.12 (s) | 3.13 (s) | Figuras 3.13 | Avisos |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [01-predecir-intervenir](../Facsímil%2020/01-predecir-intervenir.ipynb) | 224 → 2310 | 26 / 10 | OK · 1.9 | OK · 1.7 | 2 | — |
| [02-resultados-potenciales](../Facsímil%2020/02-resultados-potenciales.ipynb) | 217 → 2156 | 27 / 10 | OK · 2.1 | OK · 1.9 | 2 | — |
| [03-dag-scm-do](../Facsímil%2020/03-dag-scm-do.ipynb) | 204 → 2020 | 27 / 10 | OK · 2.1 | OK · 2.0 | 2 | — |
| [04-dseparacion-ajuste](../Facsímil%2020/04-dseparacion-ajuste.ipynb) | 197 → 1962 | 27 / 10 | OK · 2.2 | OK · 2.1 | 2 | — |
| [05-identificacion](../Facsímil%2020/05-identificacion.ipynb) | 212 → 2107 | 28 / 10 | OK · 2.2 | OK · 2.0 | 2 | — |
| [06-aleatorizacion](../Facsímil%2020/06-aleatorizacion.ipynb) | 203 → 1924 | 27 / 10 | OK · 4.4 | OK · 3.9 | 2 | — |
| [07-potencia](../Facsímil%2020/07-potencia.ipynb) | 204 → 1893 | 26 / 10 | OK · 4.2 | OK · 3.5 | 2 | — |
| [08-ab-testing](../Facsímil%2020/08-ab-testing.ipynb) | 219 → 2118 | 27 / 10 | OK · 4.4 | OK · 3.6 | 2 | — |
| [09-factoriales-cluster](../Facsímil%2020/09-factoriales-cluster.ipynb) | 201 → 1978 | 26 / 10 | OK · 2.3 | OK · 2.1 | 2 | — |
| [10-gformula](../Facsímil%2020/10-gformula.ipynb) | 207 → 1832 | 26 / 10 | OK · 2.2 | OK · 2.2 | 2 | — |
| [11-propensity](../Facsímil%2020/11-propensity.ipynb) | 202 → 1781 | 26 / 10 | OK · 2.6 | OK · 2.7 | 2 | — |
| [12-matching-weighting](../Facsímil%2020/12-matching-weighting.ipynb) | 208 → 1836 | 26 / 10 | OK · 2.2 | OK · 2.6 | 2 | — |
| [13-aipw-dml](../Facsímil%2020/13-aipw-dml.ipynb) | 214 → 2005 | 26 / 10 | OK · 12.6 | OK · 13.7 | 2 | — |
| [14-uplift-heterogeneidad](../Facsímil%2020/14-uplift-heterogeneidad.ipynb) | 202 → 1941 | 26 / 10 | OK · 6.4 | OK · 7.0 | 2 | — |
| [15-instrumentales](../Facsímil%2020/15-instrumentales.ipynb) | 202 → 1697 | 26 / 10 | OK · 2.0 | OK · 2.2 | 2 | — |
| [16-discontinuidad](../Facsímil%2020/16-discontinuidad.ipynb) | 196 → 1821 | 26 / 10 | OK · 2.2 | OK · 2.3 | 2 | — |
| [17-diferencias-diferencias](../Facsímil%2020/17-diferencias-diferencias.ipynb) | 211 → 1817 | 26 / 10 | OK · 2.2 | OK · 2.4 | 2 | — |
| [18-control-sintetico](../Facsímil%2020/18-control-sintetico.ipynb) | 206 → 1790 | 26 / 10 | OK · 2.7 | OK · 3.0 | 2 | — |
| [19-mediacion-frontdoor](../Facsímil%2020/19-mediacion-frontdoor.ipynb) | 211 → 1921 | 26 / 10 | OK · 2.0 | OK · 2.6 | 2 | — |
| [20-longitudinal](../Facsímil%2020/20-longitudinal.ipynb) | 199 → 1773 | 27 / 10 | OK · 2.1 | OK · 2.5 | 2 | — |
| [21-sensibilidad](../Facsímil%2020/21-sensibilidad.ipynb) | 202 → 1886 | 26 / 10 | OK · 2.1 | OK · 2.1 | 2 | — |
| [22-transportabilidad](../Facsímil%2020/22-transportabilidad.ipynb) | 206 → 1906 | 26 / 10 | OK · 2.3 | OK · 2.0 | 2 | — |
| [23-off-policy](../Facsímil%2020/23-off-policy.ipynb) | 204 → 2003 | 27 / 10 | OK · 2.2 | OK · 2.0 | 2 | — |
| [24-laboratorio-integrador](../Facsímil%2020/24-laboratorio-integrador.ipynb) | 301 → 2990 | 30 / 11 | OK · 2.0 | OK · 2.0 | 4 | — |

## Reproducir la auditoría

Instala las dependencias de una sola serie y el controlador requirements-dev.txt en un entorno dedicado. Ejecuta python scripts/comprobar_fXX.py --ejecutar (sustituye XX) o python scripts/comprobar_run_all.py --facsimil XX --report informe.json. Para probar instalación desde un kernel sin paquetes usa --allow-install. --repeat-practice vuelve a ejecutar las celdas manipulables en el mismo kernel, sin cambiar el notebook publicado.

Los resultados seleccionados de validación y las métricas históricas de los ZIP permanecen intactos. Cualquier experimento nuevo debe mantener la unidad experimental, los datos reservados y sus condiciones; una prueba verde no certifica que el modelo sirva para producción.

## Comprobaciones de publicación local tras corregir Colab

Las 141 series autónomas se volvieron a ejecutar completas sobre los bytes
finales en cada intérprete (282 ejecuciones). Las 35 legadas no cambian.
Se registraron seis familias de bootstrap y F20.24 con ensurepip prohibido
y paquetes anfitriones intactos, además de la prueba de instalación legada.
Los 82 cuadernos F17–F20 verifican pie e IDs de los SVG recién calculados.
Las 20 pruebas de catálogo, vistas y contrato pedagógico pasan, incluidas
las pruebas negativas del bootstrap y la carpeta de capítulo. La guía
original 35/35 y el check web 54/54 de la revisión pedagógica previa se
conservan; el cambio posterior solo afecta al bootstrap de los notebooks.

El rebuild Astro final y las 175 descargas HTTP 200 son byte exactas con
el repo (27.986.716 bytes). El catálogo web móvil contiene los 175 enlaces
Colab y 175 descargas (390 px, sin desbordamiento). Las imágenes de
referencia, ZIP y resultados originales no se modificaron. La corrección
se probó en Colab con la variante manual de F20.24; queda confirmar el
head final tras publicar la rama de PR, antes de fusionar.
