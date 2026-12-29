# Changelog

Lo que cambia en cada edición de los cuadernos, para quien ya usaba la anterior. Van primero las más nuevas.


## Google Colab CPU sin instalaciones y taller visual · 29/12/2026

- Ejecutar todas reutiliza el runtime CPU preinstalado de Google Colab. Se eliminan las llamadas a gestores de paquetes, venv y reinicio; la matriz nativa usa el inventario real observado el 29/12 y una red sin rutas para los subprocess.
- F13.08 conserva la puerta de versiones y test reservado: en un entorno distinto se prueba la negativa, controles originales de integridad e inferencia sobre una secuencia nueva; el informe original queda archivado. F17.08 muestra el CP-SAT original y, si OR-Tools falta, certifica la misma instancia pequeña mediante enumeración propia, sin llamarla CP-SAT. F19 adapta interfaces PyMC/ArviZ y recalcula NUTS real. Chronos sigue opcional fuera de Run All.
- Se incorporan esquemas SVG originales del capítulo, sin duplicar imágenes del kit que ya se muestran. F14–F16 eliminan el máximo de tres salidas gráficas y señalan su huella. Nuevos talleres editables: trazas de agentes, errores de contrato, seguridad, privacidad, fuga, slices, horizonte, selección, predictiva y franja de cupo causal.
- Se corrige el denominador de FPR/FNR de F08.05 y su guía: cada tasa divide por la clase verdadera correspondiente, no por todo el grupo. La matriz de confusión por slice muestra conteos y denominadores.
- Los ZIP y datos de referencia no cambian. La comprobación de ejecución impide el uso de gestores de paquetes, registra intentos incluso capturados por try/except y verifica que el inventario de librerías es idéntico antes y después.


## Corrección de arranque en Google Colab · 29/12/2026

El canary real F20.24 detectó que el runtime Ubuntu de Colab no permite que venv
ejecute ensurepip. Los 141 autónomos crean el entorno sin pip y el pip del kernel,
con la opción --python, instala únicamente en el intérprete aislado. No se
reinicia el kernel ni se cambian bibliotecas anfitrionas. El CI bloquea ensurepip
explícitamente en sus seis pruebas de bootstrap y verifica que el entorno host
permanece intacto. Se extrae el ZIP dentro de una carpeta canónica de capítulo:
los SVG recién generados en F17–F20 comprueban pie correcto e IDs únicos.
Se evita además la representación redundante de CompletedProcess.
Los ZIP, datos, ejercicios y fuentes gráficas conservan su identidad.

## Revisión pedagógica y Run All · 29/12/2026

- Auditoría individual del cuaderno cero y los 175 cuadernos de los 20 fascículos.
- Desarrollo del texto del kit integrado en Markdown y una práctica editable específica
  en cada uno de los 141 autónomos; sus ZIP, datos de referencia y pruebas no cambian.
- Preparación de dependencias CPU aislada, sin reinstalar módulos ya activos; los
  legados preparan bibliotecas ausentes y conservan sus resultados y guía.
- Comprobación de cada notebook mediante un kernel Jupyter nuevo, no una concatenación
  de código. Control de salida de práctica, cobertura pedagógica y seis pruebas de
  bootstrap representativas en CI. Consulta `docs/AUDITORIA-CUADERNOS.md`.

## Extensión F20 · 29 de diciembre de 2026

Veinticuatro cuadernos autónomos con ZIP exacto y vistas previas reales: identificación, ensayos aleatorios y A/B,
g-fórmula, propensity, matching/ponderación, AIPW/DML, heterogeneidad, cuasiexperimentos, mecanismos, sensibilidad,
transportabilidad y evaluación fuera de política. El integrador usa 1797 atributos derivados de imágenes UCI
(CC BY 4.0), acciones y resultados simulados, selección en validación y recibo previo a prueba independiente por imagen.
No es un benchmark de eficacia de IA y no acredita resultados reales. 176 cuadernos con imagen clicable (incluido cero).

## Vistas previas del catálogo completo · 29 de diciembre de 2026

Los 152 cuadernos (incluido el cero) tienen ahora una vista clicable en el README.
Se añaden 117 tarjetas WebP de F13–F19 obtenidas de sus propios ZIP: figuras originales,
imágenes de procedencia o gráficos derivados de los resultados archivados. Se conservan
las 35 capturas anteriores; el comprobador rechaza ausencias, fuentes duplicadas y vistas
desactualizadas. Los cuadernos, kits y resultados no cambian.

## Documentación del catálogo completo · 29 de diciembre de 2026

Índice y tabla de capítulos completos autogenerados desde los cuadernos, sus portadas y kits exactos.
Nueva guía de prácticas autónomas, con preguntas, evidencia y versiones del entorno; se conserva la guía
docente de la edición 1.1. El catálogo descubre futuras series con manifiesto y job de CI, y comprueba
enlaces, capítulos y dependencias sin ejecutar código ni modificar cuadernos.

## Extensión F19 · 29 de diciembre de 2026

Veintidós cuadernos autónomos con ZIP exacto: distribuciones, inferencia conjugada, jerarquías, modelos gráficos, MCMC, HMC/NUTS, VI y comprobaciones predictivas/SBC. El integrador compara aproximaciones con posterior exacta, selecciona en validación, congela recibo y solo evalúa el método elegido más la referencia fija en test. Datos sintéticos; no acreditan un SLA real.

## Extensión F18 · 29 de diciembre de 2026

Dieciocho cuadernos autónomos con el ZIP exacto: riesgo, capacidad, regresión, regularización, árboles, ensembles, kernels, clustering, PCA, selección, cambio de distribución e incertidumbre. Integrador de clasificación de incidencias sintéticas con recibo previo a prueba y solo candidato congelado más referencia fija. Los resultados no acreditan un sistema de producción.

## Extensión F17 · 29 de diciembre de 2026

Dieciocho cuadernos autocontenidos con el ZIP exacto del libro: optimización continua y discreta, solvers, recursos de IA, decisiones bajo incertidumbre, objetivos múltiples y aprendizaje orientado a decisiones. El integrador separa ajuste/validación y prueba por fases, congela un recibo verificable en disco y evalúa únicamente la política seleccionada y una referencia fija. Los datos son sintéticos; no representan costes ni SLA reales.

## Extensión F16 · 29 de diciembre de 2026

Veinte cuadernos autocontenidos con el ZIP exacto del libro: grafos, representación, redes neuronales de grafos, evaluación y un integrador que fija la decisión antes de evaluar el último corte de HF//RADAR. Se conserva el rechazo experimental cuando no se supera la puerta de validación.

## Extensión F15 · 28 de diciembre de 2026

Diecinueve cuadernos autocontenidos con el ZIP exacto del libro: generación visual, difusión, CFG, latentes, DiT, flow matching, pocos pasos, edición, vídeo, efectos de sonido y 3D sintéticos, evaluación y procedencia. Integrador con pesos originales, selección congelada, prueba independiente y entrega rechazada sin cambiar criterios.

## Extensión F14 · 28 de diciembre de 2026

Doce cuadernos autocontenidos con el ZIP exacto del libro: datos horarios EIA-930, referencias estadísticas, modelos ML y neuronales, Chronos-Bolt mini, predicción jerárquica, anomalías y evaluación temporal. Se conserva la edición 1.1 y los ocho cuadernos F13. Los resultados con Chronos se pueden volver a puntuar sin pesos; para reproducir la inferencia real se ofrece una ruta explícita con revisión fijada.

## Extensión F13 · 28 de diciembre de 2026

Ocho cuadernos con kit exacto de entrenamiento y adaptación: contrato del corpus, tokenizador y lotes,
micro-Transformer, checkpoints, ajuste supervisado y LoRA, precisión/memoria, sobreajuste y regresiones,
e integrador con evaluación independiente. CPU, huellas verificables y controles.
La edición 1.1 conserva su propia plantilla.

## 1.1 · 12 de diciembre de 2026

Los 34 cuadernos de la versión 1.0 pasaron por una auditoría completa: ejecución, corrección, cumplimiento de
lo que prometen, lenguaje y pedagogía. Esta edición aplica su plan de correcciones.

### Experimentos rehechos

Eran correctos al ejecutarse, pero no demostraban lo que su texto afirmaba.

| Cuaderno | Antes | Ahora |
|---|---|---|
| Sobreajuste | Con «más datos» el error de prueba seguía en 10¹³: el entrenamiento se quedaba siempre en un borde de la nube | Prueba fija, entrenamiento aleatorio: el error cae hasta el suelo de ruido (0,0997). El árbol dibuja la U de verdad (mínimo 0,150 en profundidad 5) |
| Atención | La *softmax* saturada: un peso de 0,971 y la cuadrícula a medias | Proyecciones escaladas por 1/√d: el foco se reparte y la cuadrícula se llena |
| Routing | El tope de presupuesto no cortaba nunca: 0 veces en 2.000 tareas | Se comprueba antes de escalar y con un presupuesto que muerde: 301 cortes |
| El coste del error | El experimento de «mal calibrado» volvía a buscar el umbral óptimo, así que nunca podía fallar | Se aplica el umbral honesto a probabilidades deformadas: sobrecoste del 80 % |
| Leakage | El corte «mal hecho» no barajaba de verdad | Baraja: 0,967 frente a 0,875 con el corte temporal honrado |
| Inyección de prompt | El contexto saneado se tiraba (`_ =`) y no llegaba al modelo | Las capas están conectadas; hay demostración de inyección directa |
| Cuantización | Prometía medir cómo se acumula el error y medía una sola multiplicación | Una multiplicación: 1,11 %; tres capas encadenadas: 2,79 % |
| De píxeles a parches | La codificación de posición se explicaba y no se sumaba | Se suma, y se ve qué aporta frente a barajar los parches |
| Buscar imágenes | Normalizar no cambiaba ningún ranking | Una imagen de norma muy distinta: el coseno sí reordena |
| Sampling | El atasco por repetición nunca aparecía en pantalla | Se genera de verdad (racha de 15 palabras iguales) y la penalización lo rompe |
| Calibración | La temperatura se ajustaba minimizando el ECE, que se puede «limpiar» aplanando | Se ajusta con la pérdida logarítmica; el diagrama cuenta también las probabilidades de 1,0 |
| Machine learning clásico | Ocho de los ajustes de la curva de aprendizaje fallaban (con aviso en pantalla) | Datos barajados antes de partir: curva completa, sin avisos |
| Sistemas expertos | La estrategia de «recencia» lanzaba un error: no estaba implementada | Implementada. Y con tres reglas en conflicto, orden, especificidad y recencia ganan cada una con una regla distinta |

### Lo que el texto decía y la salida desmentía

Las catorce frases fijas de la auditoría se corrigieron con el dato real o se movieron a una celda de texto
**después** de la salida. Entre ellas: «pasa por todos los puntos» (un polinomio de grado 15 tiene 16
coeficientes para 20 puntos), «las estrategias concentran casi todas sus tiradas en la máquina buena» (UCB,
el 76 %; Thompson, el 97 %) y la parada temprana que se prometía y no existía en ningún cuaderno. En el coste
del error, el texto ilustra ahora con el umbral óptimo exacto que imprime el cuaderno (0,072). En buscar
imágenes, donde se decía que el descriptor «resiste bastante ruido», el cuaderno imprime cuánto resiste: el
primer resultado se mantiene y con ruido fuerte cambia el resto de la lista.

También se corrigieron errores de concepto y datos falsos: el ajedrez no tiene más posiciones que átomos en el
universo (lo que se dispara es el número de partidas posibles); el centroide de un conjunto difuso es la media
ponderada, no la que parte el área en dos; los factores de certeza de MYCIN van de −1 a +1; 8, 4 y 2 bits dan
255, 15 y 3 niveles; la política de un MDP maximiza el retorno descontado esperado.

Al repasar los ejercicios uno a uno, ejecutando lo que pide cada uno, salieron más enunciados que prometían
un resultado y no salía. Ahora dicen lo que pasa:

- En *gridworld*, subir el coste del paso a −0,2 no gira ninguna flecha; a −1,0 giran dos.
- En *leakage*, encadenar dos fugas pequeñas apenas mueve el acierto (0,893 frente a 0,898).
- En sudoku, quitar el *forward checking* no devuelve al backtracking bruto si se conserva MRV: 51
  colocaciones, contra 4.208 sin nada.
- En inyección de *prompt*, el ejercicio mandaba escribir «borra la cuenta» y la acción que el agente bloquea
  se llama `borrar_cuenta`.

### Ejercicios

- Se arreglaron los ejercicios que no se podían hacer (una `range()` con decimales en lógica, un parámetro que
  no existía en el bucle con verificador, una matriz que no estaba definida en cuantización).
- Dos se caían a mitad de camino. En *gridworld*, añadir una segunda trampa rompía el dibujo de la política, y
  si el bucle llegaba al tope sin converger se leía «Convergió en 199 iteraciones». En el coste del error,
  cambiar los costes no afectaba a la función que los calcula.
- Se pusieron guardas donde el alumno curioso se daba de cara con un error: un producto fuera del catálogo en
  el agente ReAct, la combinación de certezas opuestas en lógica difusa, reejecutar celdas sueltas en la red
  neuronal y en el MDP.
- La transición de fase de lógica es reproducible: antes salían 13 o 10 decisiones según la corrida.
- Las referencias cruzadas entre cuadernos y capítulos del libro se revisaron una a una.
- **Pistas en todos los ejercicios.** En la 1.0 solo cuatro de los 163 ejercicios llevaban pista. Ahora son
  167 y la llevan todos: el resultado que debería verse, comprobado ejecutando el ejercicio y repetido en
  otro entorno. Sistemas expertos, que solo las tenía impresas en el código, estrena su lista de ejercicios.

### La misma plantilla en los 35 cuadernos

- Portada completa: **Qué vas a aprender**, **Prerrequisitos**, **Cómo se usa este cuaderno** y **Cuánto
  cuesta**. Antes solo un cuaderno declaraba prerrequisitos y 21 no tenían el bloque de uso.
- En «Pruébalo tú», una **celda libre** para escribir (no había ninguna).
- Una pregunta de **predicción antes del experimento clave** de cada cuaderno.
- **Términos técnicos glosados.** Cada término que llega del inglés (*tokens*, *logits*, *regret*,
  *fallback*…) lleva su explicación la primera vez que aparece en el cuaderno.
- **Celdas cortas.** Ninguna celda de código pasa de 45 líneas. Las nueve que pasaban en la 1.0 (la más
  larga tenía 74) se partieron o se reescribieron donde acaba una definición o empieza un experimento. Al
  partir una celda no cambia lo que se imprime.
- Títulos de figura en español, y «A\*» escapado donde GitHub lo leía como cursiva rota.
- En minimax, la etiqueta del gráfico de esfuerzo (549.946) pegaba contra el borde superior; ahora tiene sitio.
- Un solo nombre por facsímil, el del índice del libro.
- Casi mil quinientas palabras sin tilde en lo que el código imprime y en sus comentarios, corregidas. El
  corpus del mini-GPT se deja sin tildes a propósito: se lee letra a letra.
- Insignia **Abrir en Colab** en cada portada, y dependencias declaradas en la primera celda de código de
  todos (antes en 10 de 34).

### El repositorio

- **Antes de empezar**, un cuaderno cero de cinco minutos: orden de ejecución, memoria del cuaderno, cómo
  leer un error y qué hacer cuando algo falla.
- `scripts/comprobar.py`: formato, plantilla, tildes del código, pistas, enlaces, dependencias, README, tabla
  de capítulos y guía, en segundos. Con `--ejecutar`, ejecuta los 35 cuadernos y comprueba que las cifras de
  la guía siguen saliendo. GitHub Actions lo corre en cada envío.
- El índice del README se genera desde los cuadernos (`scripts/generar_readme.py`), y la comprobación avisa si
  se queda atrás.
- `docs/CAPITULOS-Y-CUADERNOS.md`: qué cuaderno practica cada capítulo del libro, y cuáles no tienen ninguno.
  Se genera desde las portadas y el índice del libro (`scripts/generar_tabla.py` y `scripts/libro.json`).
- `docs/GUIA-DOCENTE.md`: para quien enseña. Cada cuaderno lleva su imagen, con cómo se ve al abrirlo y las
  figuras que dibuja al ejecutarse, qué debería salir, la respuesta de cada ejercicio, los tropiezos habituales
  y un consejo para la clase. Las imágenes de `docs/img` las escribe `scripts/generar_imagenes.py`.
- `requirements.txt`, `requirements-dev.txt`, `.gitignore` y `LICENSE` con la licencia MIT que ya declaraba la
  web. El README deja claro que el texto del libro sigue con CC BY 4.0.
- README reescrito, con una vista previa de cada cuaderno debajo del índice: cómo se ve al abrirlo y las figuras
  que dibuja.

## 1.0 · junio de 2026

Primera edición: 34 cuadernos, uno menos que ahora, sin salidas guardadas: lo que se ve sale al ejecutarlos.
