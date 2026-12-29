# Guía para quien enseña

Los cuadernos de este repositorio están pensados para que cada persona los recorra sola, ejecutando. También
sirven para enseñar con ellos, en un aula, en un taller o en un grupo de estudio. Esta guía es para quien los usa
con otras personas. Esta guía se centra en los 34 cuadernos de la edición 1.1 (F01–F12) y el cuaderno cero.
Las series autónomas desde F13 tienen la [guía de laboratorios](GUIA-LABORATORIOS.md), generada desde
la evidencia y preguntas de sus cuadernos; sus README internos aportan retos y criterios de entrega.
Por cada cuaderno de la edición 1.1 dice qué debería salir de cada experimento, qué respuesta tiene cada
ejercicio, dónde tropieza quien lo recorre y cómo enseñarlo en directo.

Las cifras de «Qué debería salir» no se han escrito de memoria: salen de ejecutar cada cuaderno de arriba abajo,
sin cambiar nada. Y `python scripts/comprobar.py --ejecutar` vuelve a comprobarlas cada vez, así que si un
cuaderno cambia y la guía no, la comprobación avisa.

## Cómo usar esta guía

- **Para preparar una sesión**, leer «Qué debería salir» y «Para la clase» del cuaderno, y ejecutarlo entero una
  vez antes de llevarlo a clase.
- **Para responder o corregir**, «Ejercicios» trae la respuesta de cada ejercicio de «Pruébalo tú», en el mismo
  orden y con su mismo título. Cada ejercicio lleva además una pista en el propio cuaderno; la respuesta de aquí
  la desarrolla y señala el error típico.
- **Para anticiparse a las dudas**, «Tropiezos habituales» reúne lo que suele fallar en ese cuaderno.
- **Para verlo sin abrirlo**, cada sección empieza con una imagen del cuaderno: su primera pantalla y
  todas sus figuras, en el orden en que salen.

## Qué conviene saber de los cuadernos de la edición 1.1

- **Tienen memoria y cuentan el orden de ejecución.** Lo que una celda calcula se queda en el cuaderno para las
  siguientes. Ejecutarlas en desorden da resultados que no cuadran con el texto. Ante cualquier cosa rara:
  reiniciar el cuaderno y ejecutarlo entero de arriba abajo. El cuaderno cero enseña a hacerlo.
- **Los datos y las semillas están fijos.** Las cifras de esta guía son referencias verificadas;
  las versiones de bibliotecas y plataformas pueden introducir variaciones de coma flotante. En particular: el mini-GPT, que entrena de verdad y varía un
  poco entre corridas (sus cifras orientativas van entre comillas invertidas), y los tiempos de ejecución, que
  dependen de la máquina.
- **Llegan sin salidas a propósito.** Los números y las figuras aparecen al ejecutar. En Google Colab viene todo
  suele haber paquetes disponibles, pero no se garantiza que estén todos o en las versiones correctas.
  En Colab, Ejecutar todas utiliza el runtime preinstalado sin instalaciones ni reinicios. En un ordenador propio, prepara antes `python -m pip install -r requirements.txt`. Para los kits autónomos,
  sigue las instrucciones de cada cuaderno.
- **Cuánto duran.** Lo que estima la portada de cada uno suma unas diez horas para los 35. La mayoría van de 15 a
  20 minutos; los seis del facsímil 12 son los más largos, y el mini-GPT es el único cuya ejecución tarda más de
  un minuto (entrena).
- **Para elegir cuaderno por capítulo del libro**, `docs/CAPITULOS-Y-CUADERNOS.md` dice qué cuaderno practica cada
  capítulo de cada facsímil, y cuáles no tienen ninguno todavía.
- **Si se cambia un cuaderno**, `python scripts/comprobar.py` comprueba en segundos su formato, su plantilla, las
  tildes del código y que todos los ejercicios llevan pista; con `--ejecutar` lo ejecuta y comprueba también que
  esta guía sigue diciendo lo que sale. Si se cambia un experimento, hay que actualizar a la vez el texto del
  cuaderno y el «Qué debería salir» de su sección aquí; si cambian su portada o sus figuras, su imagen se
  renueva con `python scripts/generar_imagenes.py --solo <cuaderno>`.

## Antes de empezar

### Antes de empezar: cómo usar estos cuadernos
`00-antes-de-empezar.ipynb`

![Principio del cuaderno y figuras que dibuja](img/00-antes-de-empezar.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La primera celda saluda: «Hola. Esta línea la ha escrito Python al ejecutar la celda: no estaba escrita en
  el cuaderno.»
- La del descuento imprime «Un producto de 100 € con un 20% de descuento cuesta 80 €.»
- La de saltarse el orden provoca un `NameError` controlado y, al final, lista lo que el cuaderno recuerda:
  «['precio', 'descuento', 'final']».
- La de errores enseña los tres mensajes típicos en versión miniatura: `NameError`, `ValueError` y
  `ZeroDivisionError`.
- No hay ningún gráfico: este cuaderno es de salidas de texto y no figura nada.

**Ejercicios.**
1. **Rompe el descuento.** Sale «Con un 200% de descuento cuesta -100 €.»: un precio final negativo y sin
   ninguna queja del intérprete. Es la demostración de que Python ejecuta y no valida.
2. **Crea tu propia variable.** Con la celda nueva y el `print` descomentado, ejecutando todo sale «Hola, tu
   nombre». Tras reiniciar la sesión y ejecutar solo esa celda: `NameError: name 'nombre' is not defined`.
   Error típico: descomentar de paso las líneas del ejercicio 3 (las de `precio`) y mezclar dos ejercicios en
   la misma prueba.
3. **Comprueba cuánto dura el recuerdo.** La celda de abajo imprime `200.0` (250 con el 20 %); la de la
   sección 2, al volver a ejecutarse, dice otra vez «80 €»: la celda reejecutada reasigna `precio = 100` y
   pisa el cambio. La memoria dura hasta que otra celda escribe encima.

**Tropiezos habituales.**
- Ejecutar una celda suelta nada más abrir el cuaderno: `NameError` que parece una avería; basta «Ejecutar
  todas».
- Fiarse de la salida que ya está junto a la celda: es de la última ejecución, no del código actual; tras
  cambiar un dato, hay que reejecutar lo de abajo.
- En la celda de ejercicios, descomentar más líneas de la cuenta y mezclar los dos ejercicios.
- Creer que un error rompe algo: solo importa la última línea del mensaje, y «Reiniciar sesión» lo deja todo
  como recién abierto.

**Para la clase.** Antes de ejecutar, preguntar qué creen que hará la celda 7 si se ejecuta sin la 5, y
dejar que lo comprueben. Enseñar en directo dos momentos: el `NameError` controlado de la sección 3 (no
rompe nada) y la trampa de la salida vieja (cambiar el descuento de la sección 4 sin reejecutar la sección
2). El cuaderno tarda menos de un minuto entero y no dibuja ningún gráfico: sirve como calentamiento del
primer día, y conviene ejecutarlo todo una vez antes de tocar nada para que nadie empiece con errores
ajenos al contenido.


## Facsímil 01 · Los cimientos

### Una red neuronal a mano, con NumPy
`Facsímil 01/02-red-neuronal-a-mano.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-red-neuronal-a-mano.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La neurona sola se queda atascada en «Aciertos: 2 de 4 · pérdida final 0.6931 (no baja de ahí)», con
  probabilidades `[0.5 0.5 0.5 0.5]`: una recta no separa el XOR.
- La red 2-4-1 resuelve «Aciertos: 4 de 4 · pérdida 0.697 -> 0.0012», con probabilidades
  `[0.001 0.999 0.999 0.001]`, y su frontera pasa de recta a curva (secciones 4, 7 y 8).
- Experimento A (neuronas): 1 → `0/10`, 2 → `9/10`, 3 → `9/10`, 4 → `10/10`, 8 → `10/10`.
- Experimento B (activación): sigmoide `10/10`, tanh `10/10`, ReLU `7/10` (neuronas muertas).
- Experimento C (ritmo): el mejor es `lr=5.0` (pérdida `0.0004`); con `lr=0.01` casi no baja (`0.6925`) y
  con `lr=50` converge a algo malo (`6.0137`).
- En las lunas, «Acierto en entrenamiento …: 0.984» y «Acierto en prueba …: 0.980», con la frontera curva
  dibujada. En total, 7 figuras.

**Ejercicios.**
1. **Sube el ruido de las lunas** Con `noise=0.4` el acierto queda en 0.904 de entrenamiento y 0.900 de
   prueba: casi a la par, así que la frontera sigue razonable y no hay sobreajuste grave todavía; lo que
   cae es el techo alcanzable, porque los datos ya no se separan del todo.
2. **Cambia las 8 neuronas** Con 2 neuronas: 0.864 / 0.880 (la frontera no llega a curvarse). Con 64:
   0.976 / 0.980, casi lo mismo que con 8. Error típico: cambiar solo `(2,8)` y olvidar `(8,1)` y
   `np.sqrt(2/8)`, que da un error de formas al multiplicar.
3. **Usa ReLU** Con las mismas 4000 épocas: 0.980 de entrenamiento y 0.960 de prueba (tanh: 0.984 y
   0.980). No aprende más rápido en este problema pequeño. Tropezón habitual: cambiar `tanh` solo en el
   entrenamiento y dejar la de `acierto` y la malla del gráfico, con lo que la red entrena con ReLU y
   «predice» con tanh.
4. **Tres clases:** Con `make_blobs(n_samples=300, centers=3, cluster_std=1.2, random_state=0)`, salida
   2→8→3 con softmax y etiquetas one-hot, la red acierta ~0.86 sobre los 50 de prueba; por ejemplo, el
   primer punto de prueba recibe probabilidades `[0.679 0.067 0.254]` y se clasifica como clase 0.

**Tropiezos habituales.**
- En las variaciones de las lunas, tocar una sola de las tres cifras de la red: las matrices dejan de
  cuadrar y la celda se para con un error de formas.
- Mezclar activaciones al probar ReLU: la derivada `(1-a1**2)` es de tanh y no vale para ReLU, que usa
  `(a1>0).astype(float)`.
- Interpretar la pérdida 0.6931 como un fallo: es ln(2), el punto de partida del azar puro; la neurona
  sola no puede bajar de ahí.
- Si al reejecutar celdas sueltas la sección 8 sale rara, es que se han pisado los pesos: la celda usa
  las copias `W1_xor…` guardadas en la sección 5 justamente para evitarlo; ejecutar de arriba abajo.

**Para la clase.** Antes de ejecutar la sección 5, pedir que predigan cuánto ajustará la red de 2→4→1
(¿4 de 4?), y antes de la sección 7, qué cambiará la frontera entre la época 0 y la 200. Convienen
ejecutarse en directo las secciones 5 a 8 (la derivación de δ=p−y y la cámara lenta); el experimento C
merece una pausa porque la sorpresa es que el mejor ritmo es `lr=5.0`. Si hay poco tiempo, las secciones
9 a 11 pueden verse solo por sus tablas impresas. La ejecución completa tarda unos diez segundos de CPU
(7 figuras) y el cuaderno entero pide unos 20 minutos con calma.

### Entrenamiento vs inferencia: el sobreajuste, en directo
`Facsímil 01/03-sobreajuste-en-directo.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-sobreajuste-en-directo.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- «20 puntos para ENTRENAR, 10 para EVALUAR (que el modelo NO verá al entrenar)», con la figura de la
  verdad, el ruido y los dos conjuntos.
- La curva en U: «Error de entrenamiento mínimo en grado 15 (siempre el más complejo)» y «Mejor error de
  PRUEBA en grado 4: ese generaliza.»
- La defensa «más datos» cae de `3.52e+08` con 15 puntos a `0.144` con 50 y `0.0997` con 300, aplastándose
  contra el suelo del ruido.
- La validación cruzada elige «El grado con menor error de validación cruzada es 5, elegido SIN espiar el
  test.»
- El árbol imprime su tabla: el error de prueba mínima en profundidad 5 (`0.150`), remonta hasta `0.205`
  y se queda en meseta, mientras el de entrenamiento llega a `0.000`. Siete figuras en total.

**Ejercicios.**
1. **Sube el ruido** Con 0.8 en la celda de los datos, el grado 15 se desquicia más y la U se corre a la
   izquierda: «Mejor error de PRUEBA en grado 1: ese generaliza.» (antes era el 4). Con tanto ruido, hasta
   una recta defiende; el suelo de la U también sube.
2. **Compara Ridge y Lasso** Lasso ya con `alpha=0.01` anula 14 de los 16 coeficientes y con `alpha=1.0`
   los 16 (salta un aviso de que no converge; no es un error). Ridge con `alpha=0.1` encoge sin anular.
   Error típico: pedir `m.coef_` al pipeline entero (`AttributeError`) en vez de
   `m.named_steps["lasso"].coef_`.
3. **Baja el ruido** Con 0.10 en los dos sitios de la sección 5, el suelo baja a lo que promete σ²=0.01:
   la serie acaba en `0.00814` con 300 puntos (con `n=50`, `0.0118`). Tropezón: cambiar solo uno de los
   dos `0.35` (el de la prueba fija o el de `err15`) y ver un suelo a medias.
4. **Poda el árbol** Con `min_samples_leaf`, 1 hoja de una muestra deja la prueba en `0.205`; con 5
   muestras mínimas baja a `0.140`; con 50 ya infraajusta (`0.427`, y el error de entrenamiento se dispara
   a `0.417`). Otra forma de regularizar, con su propio punto óptimo.

**Tropiezos habituales.**
- Elegir el modelo mirando el error de entrenamiento: siempre proclama ganador al grado 15.
- Espiar el test para ajustar decisiones; para elegir está la validación cruzada y el test se mira una
  vez.
- El ruido de la sección 5 es independiente del de la sección 1: cambiar el de la celda de datos no
  mueve la curva de «más datos», que tiene su propia prueba fija y su propio `err15`.
- `alpha` de Lasso grande salta el aviso de no convergencia; si confunde, subir `max_iter` o bajar α.

**Para la clase.** Antes de ejecutar la celda de «más datos», preguntar qué error esperan con 300 puntos
(¿cero?) y dejar que la figura responda: el suelo es el ruido irreducible. Enseñar en directo la curva en
U (sección 3) y la tabla del árbol (sección 8), que muestra la meseta donde crecer ya no cambia nada; la
sección 7 (validación cruzada) puede resumirse si hay prisa. El cuaderno se ejecuta en unos dos segundos
de CPU (7 figuras) y pide unos 18 minutos con calma; las cuatro variaciones de «Pruébalo tú» añaden pocos
minutos más si se reparten entre la clase.

### Machine learning clásico que decide de verdad
`Facsímil 01/04-ml-clasico-que-decide.ipynb`

![Principio del cuaderno y figuras que dibuja](img/04-ml-clasico-que-decide.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- «Vocabulario: 185 palabras», con las más distintivas por IDF («usuario», «veo», «válida») y las más
  comunes abajo («el», «de», «la»).
- La matriz de confusión de la regresión logística: 8 incidencias bien, 1 escapada, 1 consulta molestada
  y 7 bien, con «accuracy 0.88».
- La tabla de umbrales: con 0.5 se escapa 1 incidencia y se molesta 1 consulta; con 0.35, 0 y 8.
- Los tres modelos empatan en «0.804 ± 0.128» (regresión logística y SVM) y «0.804 ± 0.078» (Naive
  Bayes); los bigramas suben el acierto «0.804 → 0.821».
- El análisis de errores: «2 mensajes mal clasificados de 17», uno con p=0.56 (consulta leída como
  incidencia) y otro con p=0.40 (incidencia leída como consulta).
- «Modelo tonto: 0.471 | nuestro modelo: 0.882», más la curva de aprendizaje. Tres figuras en total.

**Ejercicios.**
1. **Tu propio mensaje:** Con «la app no carga, tengo una reunion ya», `predict_proba` devuelve ≈0.62:
   incidencia, pero sin exceso de confianza (0.5 sería el empate).
2. **Mensaje tramposo:** Para «quería saber por qué la app se ha caído» da ≈0.56: se inclina hacia
   incidencia; el problema real pesa más que el tono de consulta. El típico caso ambiguo que el cuaderno
   planta a propósito.
3. **Pondera las clases** Con `class_weight="balanced"` la matriz pasa a [8, 1 / 2, 6]: la casilla cara
   no mejora (sigue en 1) y una consulta más acaba molestada. Con clases casi a la par, `balanced` apenas
   tiene que corregir. Tropezón: cambiar el modelo y no reejecutar las celdas de abajo, con lo que
   `pred` y `proba` siguen siendo del modelo viejo.
4. **Prueba un modelo más (RandomForest)** Con validación cruzada, ≈0.750 ± 0.156: pierde ante los
   lineales (0.804) en un corpus de 56 mensajes; además su desviación es mayor. «No siempre», como
   anunciaba la pista antigua.

**Tropiezos habituales.**
- Salida vieja tras cambiar el modelo: si solo se reejecuta la celda del clasificador, las celdas de
  abajo siguen usando `pred` y `proba` anteriores.
- Confundir `predict` (la clase) con `predict_proba` (la probabilidad que se recorta con el umbral).
- Ajustar el vectorizador con todo el dataset antes de partir: fuga de información y resultados
  inflados.
- Leer los coeficientes como sentencias: mezclan pistas reales con comodines («que», «la») si no se
  quitan las palabras funcionales.

**Para la clase.** Antes de la tabla de umbrales, pedir que anoten cuántas consultas molestadas creen
que costará recuperar una incidencia (el cuaderno lo invita) y comparar con el 1 → 8 que sale. Enseñar
en directo la matriz de confusión, la tabla de umbrales y el análisis de errores (secciones 3, 6 y 11),
que son las que enseñan a leer cómo se equivoca el modelo; las secciones 10 y 12 pueden resumirse si hay
prisa. Ejecutarlo completo lleva unos dos segundos de CPU y tres figuras; unos 18 minutos de lectura.


## Facsímil 02 · Inteligencia clásica

### Buscar en un mapa: BFS, DFS, coste uniforme y A\*
`Facsímil 02/01-busqueda-bfs-dfs-ucs-astar.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-busqueda-bfs-dfs-ucs-astar.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Sección 2: BFS, UCS y A\* traen la ruta óptima de 45 casillas, pero BFS y UCS miran 532 casillas y
  A\* solo 45; DFS encuentra enseguida una ruta de 151 casillas, nada óptima.
- Sección 4: sin desempate A\* mira 404 casillas; con el desempate por mayor g, 45. Mismo camino óptimo.
- Sección 5: sin heurística (UCS) mira 532 casillas, con la euclídea 416 y con Manhattan 45; las tres
  dan el camino óptimo.
- Sección 7 (laberinto, semilla fija): BFS y A\* dan el mínimo de 57 casillas; DFS se va a 163 y la
  voraz a 59 mirando solo 63. A\* mira 293, bastante menos que los 570 de BFS.
- Sección 8: subir w de 1.0 a 2.0 baja las miradas de 293 a 62 a cambio de un camino de 57 a 59
  casillas (+3,5 %).
- Sección 9: BFS cruza el barro (22 pasos, coste 46) y UCS y A\* rodean con coste 32; A\* lo consigue
  mirando 112 casillas frente a las 331 de UCS.

**Ejercicios.**
1. **Mueve la meta** Con `META = (16, 5)`, A\* mira solo las 6 casillas de su camino y BFS 34; la ruta
   de DFS se queda en 58: con la meta cerca, las diferencias casi desaparecen. Error típico: cambiar
   `META` y ejecutar solo la celda de la tabla, sin regenerar el mapa.
2. **Sube el peso** Con `w = 20` la tabla clona la fila de `w = 5.0`: 62 miradas y camino de 59
   (+3,5 %). Desde `w = 2` el comportamiento ya no cambia: es la búsqueda voraz con techo.
3. **Engorda el barro:** Con coste 2 los tres algoritmos dan el mismo camino: 22 pasos y coste 25. Al
   abaratarse el barro, BFS deja de perder y UCS deja de ganar: cruzar ya no es caro.
4. **Cambia la semilla** Con `default_rng(12)`: DFS da un camino de 107 casillas (óptimo: 53) mirando
   117, y la voraz 61 mirando 64. Con las semillas 7 u 11 la meta queda incomunicada y la tabla falla
   con un `TypeError`.
5. **Heurística inadmisible a propósito:** Con `3*euclidea` el camino sigue siendo el óptimo (45
   casillas) y las miradas bajan a 45: en un mapa tan despejado la trampa no se delata, aunque la
   garantía ya no existe.

**Tropiezos habituales.**
- Ejecutar celdas sueltas: la sección 5 lee `resultados["A*"]` (celda de la sección 2); sin haberla
  corrido, `NameError`.
- En el ejercicio de la semilla, un laberinto con la meta incomunicada revienta: `busqueda` devuelve
  `None` y `len(None)` lanza `TypeError`.
- Confundir pasos con coste en la sección 9: BFS «gana» en pasos (22 frente a 32) pero paga casi el
  doble (coste 46 frente a 32).
- Creer que A\* ponderado es «A\* rápido pero igual de óptimo»: con $w>1$ la garantía se pierde, y en
  el laberinto se nota (camino de 59 frente al óptimo de 57).

**Para la clase.**
Antes de ejecutar la sección 2, pedir que ordenen a mano los cuatro algoritmos por casillas miradas y
que apuesten quién trae la ruta más larga: casi nadie acierta con DFS. En directo conviene proyectar la
figura de las nubes grises (sección 3) y la del laberinto (sección 7): es donde se ve la diferencia
entre fuerza bruta y criterio. La sección 8 (A\* ponderado) y la 9 (barro) admiten recorte si hay poco
tiempo; el cuaderno completo tarda unos 2 segundos. Preguntar al cerrar: ¿por qué BFS pierde con barro
y A\* no?

### Sudoku como CSP: fuerza bruta frente a propagación
`Facsímil 02/02-sudoku-como-csp.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-sudoku-como-csp.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Secciones 2 y 5: 51 casillas vacías y 9^51 combinaciones a ciegas; el bruto coloca 4,208 valores
  hasta resolver el sudoku.
- Sección 6: los naked singles rellenan las 51 casillas solo deduciendo («Quedan por decidir: 0»).
- Secciones 7-8: propagación con MRV coloca 51 valores; el veredicto compara 4,208 frente a 51
  (ahorro del 99 %).
- Sección 9 (ablación): nada 4,208, solo FC 516, solo MRV 51, FC + MRV 51 y solo naked singles 51;
  del peor al mejor, factor x83.
- Sección 10: con el DIFICIL el bruto se rinde tras 200,000 intentos sin resolver y propagando lo
  resuelve con 45,267 colocaciones.
- Sección 12: ante el conflicto imposible, el bruto tantea 7,335 veces antes de declarar «imposible»;
  propagando lo detecta en 29 colocaciones.

**Ejercicios.**
1. **Quita la heurística MRV** La tabla de la ablación ya contiene el experimento: fila «solo FC»,
   516 colocaciones frente a las 51 de «FC + MRV». Sin MRV, el trabajo se multiplica por diez. Error
   típico: tocar la definición de `resolver_csp` en vez de sus argumentos.
2. **Quita el *forward checking*** La fila «solo MRV» da 51 colocaciones: a este sudoku ya lo llevan
   los naked singles. El contraste completo está en la fila «nada (bruto)»: 4,208.
3. **Endurece el mapa:** Con una región H vecina de A, C y E el mapa se queda sin solución con tres
   colores (`ok = False`, declarado en 27 colocaciones); con solo dos colores, tampoco hay manera.
4. **Tu propio sudoku:** Con uno fácil, los naked singles bastan («Quedan por decidir: 0»). Con uno
   duro (el DIFICIL de la sección 10) no rellenan ni una casilla de 64: el bruto se rinde (200,038
   colocaciones) y propagando resuelve con 45,267; las celdas sin límite pueden tardar mucho.
5. **Cambia el conflicto** Con un conflicto de columna (`IMPOSIBLE[7][0] = 6`): propagando lo detecta
   en 26 colocaciones y el bruto tantea 4,618 veces antes de rendirse. Mismo veredicto que en fila.

**Tropiezos habituales.**
- Sustituir `TABLERO` por un sudoku difícil clava las celdas sin límite (secciones 5 y 9): el bruto
  puede tirar minutos sin llegar a nada; conviene pasarles un `limite=`.
- Al retroceder hay que restaurar los dominios tachados por el forward checking; si no, el estado
  queda corrupto y aparecen soluciones falsas o bucles.
- Creer que el bruto «siempre es lento» o «siempre es rápido»: es una ruleta (en la tabla de huecos,
  30 huecos cuestan 39 colocaciones y 40 cuestan 52,208).
- Confundir `resolver_bruto` con `resolver_csp`: el primero no acepta interruptores, solo `limite`.

**Para la clase.**
Conviene pedir una apuesta antes de la ablación: qué recorta más, propagar o elegir bien la variable.
En directo, enseñar el mapa de calor (sección 4) y conectarlo con MRV antes de ejecutar la sección 7;
es la imagen que más se recuerda. La sección 10 (DIFICIL) es la que impresiona, pero conviene avisar de
que el bruto tarda: mantener su límite de 200,000. Si hay poco tiempo, saltar la sección 11 (estable
frente a impredecible) y conservar la 12 (detectar lo imposible). El cuaderno completo tarda unos dos
segundos; con un sudoku difícil sustituido, mucho más.

### Planificar de verdad: el mundo de bloques
`Facsímil 02/03-planificacion-mundo-bloques.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-planificacion-mundo-bloques.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Sección 3: BFS deduce sin ayuda un plan de 6 pasos explorando 18 estados, y la ejecución paso a paso
  acaba con «¿Cumple la meta?: True».
- Sección 6: la torre pasa de 14 estados explorados con 3 bloques a 6,217 con 6 (planes de 4 a 10
  pasos), sin cambiar el motor.
- Sección 7: la torre de 4 bloques tiene 125 estados alcanzables y un factor de ramificación medio de
  1.79 acciones por estado.
- Sección 10: con 5 bloques, BFS explora 722 estados y A\* 300 para el mismo plan de 8 pasos; la voraz
  mira solo 21 pero su plan sube a 12. Con 7 bloques: A\* 11,859 estados y 12 pasos; voraz 47 y 20.
- Sección 11: el intercambio A/B sale en un plan de 4 pasos (7 estados) que usa C de aparcamiento, y
  el plan cumple la meta.
- Sección 12: con el modelo roto, el estado resultante dice a la vez que B está cogido, sobre la mesa
  y con la mano vacía: imposible, y el planificador no lo detecta.

**Ejercicios.**
1. **Cambia la meta** Con la torre girada (C/B/A): plan de 6 pasos; BFS explora 17 estados y A\* 16.
   La heurística casi no ahorra con esta meta: el ahorro depende del problema, no es una constante.
2. **Añade un bloque D** Con D en la mesa y torre A/B/C/D: plan de 6 pasos, pero BFS explora 55
   estados frente a los 32 de A\*. Con un solo bloque nuevo, el agujero entre ciego y heurístico ya
   se abre. Error típico: olvidar dar de alta los hechos `('mesa','D')` y `('libre','D')`.
3. **Convierte A\* en voraz** Torre de 5: 12 pasos frente a los 8 óptimos (mirando 21 estados); torre
   de 6: 18 frente a 10 (65 estados). La voraz se aleja entre un 50 y un 80 % del óptimo.
4. **Inventa tu propio problema** Probado con B sobre A, C en la mesa y meta C sobre B: plan de 2
   pasos («coger C de la mesa», «apilar C sobre B»), meta cumplida y dibujo antes/después. El motor
   ni se entera del cambio.
5. **Rompe el modelo a propósito** Cambiando `for y in libres:` por `for y in bloques:` en la rama APILAR de
   `acciones`: el plan de la sección 3 pasa a incluir pasos contra la física (apilar B sobre A con C
   todavía encima de A) y BFS explora 44 estados en vez de 18.

**Tropiezos habituales.**
- Olvidar un efecto de borrado al modelar: los estados imposibles que salen no se detectan; el
  planificador confía en el modelo (sección 12).
- Escribir la meta incompleta: la torre son varios hechos `('sobre',x,y)` a la vez, no uno solo.
- Esperar que la voraz devuelva el plan corto: no lo garantiza, y con problemas medianos se va al
  doble de pasos.
- Suponer que la heurística siempre ahorra: con la meta girada del ejercicio 1, el ahorro es de un
  estado; la h se queda estancada casi todo el plan (sección 9).

**Para la clase.**
Conviene ejecutar primero la sección 3 tapando la salida y pedir que escriban ellos el plan a mano:
casi todos ponen «quitar C» primero, pero pocos escriben los seis pasos exactos. En directo, enseñar
la tabla de la sección 6 y el gráfico de la sección 10: es donde se ve por qué existen las
heurísticas. La anomalía de Sussman (sección 5) funciona bien explicándola antes de leerla, con la
pregunta «¿se puede lograr A sobre B y B sobre C por separado?». Si hay poco tiempo, saltar las
secciones 7 y 9 y conservar la 12 (modelar es el verdadero trabajo). El cuaderno completo tarda uno o
dos segundos.

### Decidir contra alguien: minimax y poda alfa-beta
`Facsímil 02/04-minimax-alfa-beta.ipynb`

![Principio del cuaderno y figuras que dibuja](img/04-minimax-alfa-beta.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Sección 2: el valor del juego es 0 (empate con juego perfecto) y a minimax puro le cuesta 549,946
  estados visitados.
- Sección 3: solo existen 5,478 posiciones únicas (cada una se recalculaba de media 100 veces; la más
  visitada, 2,880), y con memoria las llamadas caen a 16,168.
- Sección 4: la poda alfa-beta da el mismo valor 0 con 18,297 estados: un ahorro del 97 %.
- Sección 5: el orden cambia cuánto poda: dirigido 7,275 estados, natural 18,297, aleatorio entre
  12,003 y 17,425 (media 14,519).
- Sección 7: el jugador perfecto no pierde ninguna de las 2000 partidas contra el azar (`gana O: 0`,
  con 1,988 ganadas y 12 empates); abriendo segundo tampoco (`gana X: 0`).
- Sección 10: a profundidad 1 el jugador heurístico pierde 14 partidas contra el azar; a profundidad 3
  ya no pierde ninguna (395 ganadas), y el perfecto llega a 398.

**Ejercicios.**
1. **Juega tú contra él:** Con un bucle de `input()` sobre `mejor_jugada`, lo máximo son tablas: en la
   prueba con una secuencia razonable (centro, luego esquinas), el jugador perfecto ganó. Error
   típico: no validar que la casilla pedida está libre.
2. **Sube la profundidad** Deja de perder a partir de profundidad 2: 388 ganadas, 12 empates y 0
   derrotas contra el azar (a profundidad 1 eran 14 derrotas). La capa que cura los fallos es la
   respuesta inmediata del rival.
3. **Cambia la heurística:** Un premio de +2 al centro no cambia nada a profundidad 1: las mismas 374
   ganadas y 14 derrotas contra el azar. Lo que mejora es detectar amenazas dobles o subir la
   profundidad, no premiar casillas.
4. **Mide el tamaño de la tabla** Tras resolver el juego, `len(memo)` es 5,478 y sigue igual después
   de cientos de partidas: jugar no añade posiciones, solo consulta. Minimax puro necesitó 549,946
   visitas para resolver lo mismo.
5. **Sube a un 4×4** Hay que rehacer `GANAN` (10 líneas de cuatro), el tablero de 16 casillas y el
   bucle `juega` (también está a medida del 3×3). Sin corte, la búsqueda supera dos millones de nodos
   sin decidir; a profundidad 2 con líneas por evalua, gana 74 de 100 y no pierde ninguna contra el
   azar.

**Tropiezos habituales.**
- Creer que la poda o la memoización cambian la decisión: dan exactamente el mismo valor; solo cambian
  el trabajo (0 con las tres técnicas).
- Jugar contra el perfecto esperando ganarle con trucos: si no pierde nunca, lo mejor alcanzable es el
  empate.
- Al pasar al 4×4, olvidar que `GANAN`, el límite de 9 casillas y el propio bucle `juega` están
  escritos para el 3×3: la primera ejecución falla con un IndexError.
- Fiar del jugador heurístico a profundidad 1 porque «casi siempre gana»: pierde 14 partidas contra
  puro azar; la función de evaluación pobre se paga.

**Para la clase.**
Conviene pedir una apuesta antes de la sección 2: ¿cuántos estados tendrá el árbol del tres en raya?
El contraste entre 549,946 y las 5,478 posiciones únicas es la mejor puerta a la memoización. En
directo, enseñar el torneo de la sección 7 y dejar que alguien intente ganarle al perfecto en directo
(es el momento del cuaderno que más engancha). La sección 5 (orden de jugadas) admite recorte si hay
poco tiempo, pero la 10 (cortar y estimar) conviene conservarla: es el puente al ajedrez y al
aprendizaje por refuerzo. El cuaderno completo tarda dos o tres segundos.


## Facsímil 03 · Arquitecturas y modelos

### Atención a mano: Q, K, V y la máscara causal
`Facsímil 03/01-atencion-a-mano.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-atencion-a-mano.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La tabla de afinidades (sección 2) da valores entre -2.41 y 2.12; en la sección 3 el producto
  escalar calculado a mano coincide con NumPy (-1.2987, «coinciden: True»).
- La tabla del escalado (sección 4): sin /sqrt(d) la dispersión de los scores crece con la dimensión
  (4.55, 7.15 y 17.59 para d = 16, 64 y 256); con el escalado queda en 1.14, 0.89 y 1.10.
- Con la máscara causal el mapa es triangular: cada fila suma 1, «El» se queda un 1.00 consigo misma
  y el conteo final da «causal = 15/15 permitidas, bidireccional = 25/25».
- La salida de «duerme» calculada a mano coincide con pesos @ V («coinciden por completo: True»).
- En el ejemplo de «banco» gana «dinero» con un 42.5% de la atención.
- Las tres cabezas dibujan tres mapas distintos (correlación media 0.46) y la concatenada de 4 cabezas
  vuelve a (5, 16) tras proyectar Wo.

**Ejercicios.**
1. **Quita la máscara** Con `pesos = softmax(scores)` el mapa sale cuadrado: cada fila reparte entre
   las cinco palabras y el conteo da «bidireccional = 25/25». Sirve para clasificar (toda la frase como
   contexto) y no para generar (cada palabra vería las siguientes, que aún no existen).
2. **Sube la dimensión** Con `d = 64` las formas pasan a (5, 64); el reparto cambia de cifras (sigue
   aleatorio), pero el mapa sigue triangular y las filas suman 1: la mecánica no depende de d.
3. **Rompe el escalado:** Sin `/ np.sqrt(d)` los máximos de fila llegan a 0.9993 y 0.9839 (dos filas
   casi ciegas a una sola palabra); con el escalado, el máximo fuera de la primera palabra es 0.7921.
4. **Desambigua tú:** Con `q_banco = np.array([1.0, 0.3, 0.2, 0.1])` gana «río» con un 42.5%; con el
   máximo en el índice 2 gana «sentarse» con el mismo porcentaje.
5. **Compara las cabezas:** La correlación sale baja (0.46 en una corrida completa desde el inicio;
   1.0 serían mapas idénticos). Con `H = 8` la concatenada pasa a (5, 32) y, tras proyectar Wo,
   vuelve a (5, 16).
6. **Una frase tuya:** Con una frase de 6 palabras las formas pasan a (6, 16), el triángulo crece y el
   conteo da «causal = 21/21 permitidas, bidireccional = 36/36».

**Tropiezos habituales.**
- Ejecutar celdas sueltas: Q, K y V dependen de la semilla de la celda de arranque; si se salta o se
  vuelve a ejecutar, los números de las secciones siguientes no cuadran con el texto.
- Al cambiar `d` o `frase`, no re-ejecutar desde la celda de arranque: `n` queda viejo, la máscara n x n
  deja de encajar con los scores y la softmax falla o el mapa sale incompleto.
- Creer que el producto escalar mide significado: aquí mide alineación de vectores aleatorios; el
  significado solo aparece con entrenamiento (por eso la sección 9 monta el ejemplo a mano).
- Confundir causal con bidireccional: la única diferencia entre los dos mapas es la máscara; quitarla
  deja que cada palabra mire el futuro, lo que sirve para entender pero no para generar.

**Para la clase.**
Conviene preguntar antes de ejecutar la sección 6 por qué la primera fila del mapa tiene un solo
número, y dejar que la clase apueste qué fila saldrá más plana. Las celdas que mejor funcionan en
directo son la tabla de afinidades (sección 2), el experimento del escalado (sección 4) y la
comparación causal/bidireccional (sección 7). El ejemplo de «banco» (sección 9) es buen cierre:
cambiar `q_banco` en directo y ver cómo la atención sigue a la query. Si hay poco tiempo, se pueden
saltar la sección 8 (salida como promedio ponderado) y la correlación entre cabezas sin romper el
hilo. Duración completa: unos 18 minutos, más la discusión.

### Cómo elige palabras un LLM: temperatura, top-k y top-p
`Facsímil 03/02-sampling-temperatura-topk-topp.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-sampling-temperatura-topk-topp.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La distribución cruda da «despertar» como favorita con un 38.5% y la suma de probabilidades es
  1.0000; sumar 100 a todos los logits no la cambia (38.49% en los dos casos, «Idénticas: True»).
- La tabla de temperaturas concentra en «despertar» a T=0.5 (57%) y reparte a T=1.5 (30%); la entropía
  sube de 0.69 bits a T=0.2 hasta 2.86 bits a T=3.0, con techo de 3.00 bits.
- Top-k=3 deja siempre 3 palabras, dude o no el modelo; top-p=0.9 deja 1 en el modelo seguro y 7 en el
  dudoso, y sobre la distribución de partida mantiene 5 palabras (el 95.0% de la masa).
- El barrido de umbrales crece de forma adaptativa: 1 palabra a p=0.3, 3 a p=0.7 y 7 a p=0.99.
- La receta combinada (top-p 0.9, luego T=1.3) deja 5 palabras y hecha fuera «volar», «programar» y
  «bailar»; con T=2.0, el orden contrario deja dentro una palabra más («programar»).
- El bucle a T=0.2 sin penalización es real: 2 palabras distintas y rachas de 15; con penalización 1.5,
  8 palabras y rachas de 1.

**Ejercicios.**
1. **Pon `T = 0.1`** En la tabla, «despertar» sube al 98% (98.1% exacto) y las demás se reparten
   migajas (ninguna pasa del 2%): casi *greedy*.
2. **Cambia el umbral de top-p** A 0.5 mantiene 2 palabras (el 64.3% de la masa); a 0.99 mantiene 7
   (99.4%). Lo muestra también el barrido de la sección 4.
3. **Empata dos opciones:** Con «trabajar» y «despertar» empatadas (32.2% cada una), top-k=3 sigue
   dejando exactamente 3 palabras y top-p mantiene 4 (91.4%): el corte de top-k no se mueve, top-p se
   adapta a la masa acumulada.
4. **Sube la penalización por repetición** Con 3.0 la secuencia visita las 8 palabras y ninguna se
   repite dos veces seguidas (racha de 1); con 0.0 vuelve el bucle: 2 palabras y rachas de hasta 15.
5. **Combina a tu gusto:** Con `umbral=0.6, T=1.8` solo sobreviven «despertar» (55.5%) y
   «concentrarme» (44.5%); las otras seis quedan fuera del núcleo.
6. **Dibuja tu propia curva de entropía** Con logits casi iguales (todos entre 0.9 y 1.1) la curva
   arranca cerca del techo (2.66 bits a T=0.1) y apenas sube: una distribución plana nace con la
   entropía casi llena.

**Tropiezos habituales.**
- Creer que el modelo «elige» la palabra: da una distribución y el muestreo decide; los recuentos de la
  sección 5 cambian si se relanza la celda, porque la semilla avanza con cada tirada.
- Usar temperatura alta en tareas de precisión (extraer un dato, clasificar): ahí toca *greedy* o `T`
  baja, no creatividad.
- Confundir top-k con top-p: `k` es fijo (siempre 3 palabras), `p` se adapta (1 palabra en el modelo
  seguro, 7 en el dudoso).
- En la celda final comentada, el parámetro aparece como `penalización` (con tilde) y la función lo
  define como `penalizacion` (sin tilde): descomentarlo tal cual lanza un TypeError.

**Para la clase.**
Conviene abrir preguntando cuántas palabras «sabe» elegir un modelo (todas, con probabilidades). El
experimento clave es la tabla de temperaturas (sección 2): pedir una predicción antes de ejecutar y
comprobarla contra la salida. En directo funcionan bien el barrido de umbrales de top-p (sección 4) y
la comparación seguro/dudoso, donde top-k fracasa de forma visible. La celda del bucle (sección 7) es
la más memorable: ejecutarla sin penalización y mirar la racha de 15. Si hay poco tiempo, se puede
saltar la sección 5 (las 5000 tiradas no aportan mucho más que el conteo de palabras distintas) y el
detalle del orden de encadenado. Duración completa: unos 18 minutos, más la discusión.

### Cuantización: cómo cabe un modelo gigante en tu portátil
`Facsímil 03/03-cuantizacion-que-se-pierde.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-cuantizacion-que-se-pierde.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La matriz de pesos (1024, 1024) ocupa 4.19 MB en float32; cuantizada a 8 bits baja a 1.05 MB («4 veces
  más pequeño») y el error de cada peso (0.008416 en el ejemplo) nunca pasa de media escala (0.019694).
- El error medio por peso es 0.009854, con señal/ruido de 38.9 dB a 8 bits; a 4 bits cae a 13.7 dB y a
  2 bits a 0.2 dB.
- Un solo outlier de magnitud 60 estira la escala x12 y multiplica x12.0 el error de los pesos normales;
  el daño crece con la magnitud (x30.0 con 150) pero no con el número (1, 5 y 20 atípicos dan el mismo
  0.118130).
- La escala por fila baja el error de 0.118130 a 0.006878; la cuantización asimétrica, con datos solo
  positivos, de 0.013648 a 0.006739 (x2.0 menor).
- Cuantizada a 8 bits, una multiplicación mueve la salida un 1.11%; encadenar tres capas lo sube al
  2.79% (~2.5 veces). Por bits: 1.1% a 8, 19.9% a 4, 48.2% a 3 y 98.8% a 2.
- La tabla de memoria: un modelo de 13.000 M ocupa 26.0 GB en fp16 y 6.5 GB en Q4; de no caber en una
  tarjeta de 16 GB a caber.

**Ejercicios.**
1. **Cuantiza a 3 bits** En `rec8`, el error de una multiplicación se dispara al 48.15% (coincide con
   la fila de 3 bits del barrido, 48.2%) y en las tres capas encadenadas llega al 122.37%: la salida ya
   no se parece a la real. El límite práctico está en 4 bits.
2. **Sube la magnitud del *outlier*** No hay tope: con 300 el error de los normales se multiplica por
   58.5 y con 1000, por 81. Y diez atípicos del mismo tamaño dan el mismo error que uno solo
   (0.11813): manda el mayor.
3. **Compara las defensas:** En `pesos_out_multi`, el error global es 0.118128 y el de la escala por
   filas 0.006876: unas 17 veces menos.
4. **Datos centrados frente a datos sesgados:** Con datos centrados en 0, simétrica da 0.013648 y
   asimétrica 0.013446: se igualan (x1.0). La asimétrica solo gana cuando el rango está desplazado.
5. **Dimensiona tu hardware:** `memoria_gb(34e9, 4)` da 17.0 GB (en fp16 serían 68.0): no cabe en una
   tarjeta de 16 GB, sí en una de 24.

**Tropiezos habituales.**
- Tras cambiar `rec8` (o el bits de `cuantiza`), los rótulos impresos siguen diciendo «(8 bits)»: hay
  que fiarse de los números, no de la etiqueta.
- Confundir el error por peso (minúsculo: 0.009854) con el error de la salida: el primero se acumula
  capa a capa, y la cifra que importa es el error relativo del resultado final.
- Sobrescribir `pesos` al meter un outlier en vez de copiar la matriz: al re-ejecutar, todas las
  secciones anteriores dejan de cuadrar.
- Asumir que menos bits siempre vale: a 3 y 2 bits la salida se rompe; los formatos reales en 4 bits
  aguantan porque usan calibración y escalas por bloque, no porque el redondeo baste solo.

**Para la clase.**
Conviene abrir con la cuenta de memoria: pedir que estime cuánto ocupa un modelo de 7.000 millones de
parámetros antes de ejecutar la primera celda. El experimento clave es el del outlier (apartado 4):
preguntar primero qué pasará con un solo peso enorme y medirlo después. En directo funcionan bien el
viaje de un solo peso por la rejilla (apartado 1) y la tabla de memoria final, que conecta con la
elección de modelos para el portátil. Si hay poco tiempo, se pueden saltar la defensa asimétrica
(apartado 6) y el barrido de magnitudes del apartado 4 sin perder el hilo. Duración completa: unos 16
minutos, más la discusión.

### Un mini-GPT desde cero: constrúyelo y míralo pensar
`Facsímil 03/04-mini-gpt-desde-cero.ipynb`

![Principio del cuaderno y figuras que dibuja](img/04-mini-gpt-desde-cero.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Las secciones 1 y 2 imprimen el corpus (4216 caracteres) y el vocabulario (51 caracteres: letras con y sin
  tilde, signos y espacio); el ejemplo `'la atencion'` se codifica a números y vuelve exacto.
- La sección 3 muestra los lotes con forma (32, 64): 32 trozos de 64 caracteres, y el objetivo es el mismo
  trozo desplazado una letra.
- La sección 6 cuenta los parámetros del modelo: 350.835.
- Sin entrenar (sección 7), la generación es un revoltijo de letras, tildes y signos, sin espacios donde tocan.
- El entrenamiento (sección 8) imprime la pérdida cada 300 pasos: el train baja de ~`4,1` a `0,10`-`0,12` y
  el val toca su mínimo pronto (paso `300`) y de ahí sube hasta ~`5,3`-`5,4`: el sobreajuste anunciado en la
  celda anterior, en directo.
- Salen cuatro figuras: la curva de pérdida, el mapa de atención con su triángulo, las cuatro cabezas del
  primer bloque y las barras de las tres temperaturas. La generación de la sección 9 sale en español
  reconocible, copiando trozos literales del corpus; en la sección 11, con temperatura `0.5` y `1.0` la
  continuación sale de dentro del corpus y con `1.5` suelen aparecer palabras inventadas o costuras.

**Ejercicios.**
1. **Tu propio texto.** Probado con un texto propio sobre el pan (4892 caracteres): el vocabulario cambia (50
   caracteres frente a 51) y con él los parámetros (350.642 frente a 350.835); tras entrenar, la generación
   sale en el tema nuevo («El horno se enciende bien caliente…», «harina, sal y tiempo»), con trozos copiados
   literales y costuras evidentes. Error típico: sustituir el texto y re-ejecutar solo la sección 8, con el
   vocabulario y los pesos viejos ya desalineados de los datos.
2. **Más o menos profundidad.** Con 5 bloques: 573.939 parámetros y un entrenamiento bastante más largo
   (~`165` s frente a ~`103` s); con 1 bloque: 127.731 parámetros, mucho más rápido (~`43` s), y el texto
   generado se nota más roto. La pérdida acaba en un sitio parecido en los tres casos (val final entre ~`5,3`
   y ~`5,9`): con un corpus tan pequeño, profundidad de más no mejora la validación.
3. **Más entrenamiento.** Con `max_steps = 4000` (entrenamiento del doble de duración): el train baja despacio
   y se planta en torno a `0,10`; el val, que ya había tocado su mínimo en el paso `300`, sube sin parar hasta
   ~`6,2` al final. Más pasos no mejoran nada: hacen el sobreajuste más visible.
4. **Otra cabeza, otro bloque.** Con `bloque = 2` en la celda del mapa grande: el triángulo causal sigue
   ahí, pero el patrón cambia por completo: desaparecen la columna del primer carácter y las diagonales
   limpias, y el peso cae en manchas sueltas sobre posiciones pasadas. El título del gráfico pasa a decir
   «del bloque 3». El dibujo exacto cambia de una corrida a otra: es el único cuaderno que no da lo mismo
   en cualquier ordenador.

**Tropiezos habituales.**
- Re-ejecutar celdas sueltas rompe el estado encadenado (modelo entrenado, `contexto`, `ids`, `last_att`): si
  el mapa de atención sale de otra frase, es que las generaciones posteriores lo pisaron; basta re-ejecutar la
  celda de la sección 10.
- Cambiar el texto y no re-ejecutar desde la sección 3: el vocabulario ya no coincide con los datos y el
  entrenamiento parte de pesos que no encajan con el texto nuevo.
- Mirar solo la pérdida de entrenamiento: baja casi siempre; la de validación es la que dice si el modelo
  aprende o memoriza. Aquí toca su mínimo pronto y sube: sobreajuste esperable con un corpus diminuto, no un
  fallo.
- Esperar un ChatGPT: es un modelo base a escala de juguete que imita (y copia) el corpus; no sigue
  instrucciones ni sabe nada del mundo.

**Para la clase.**
Conviene pedir una apuesta antes de entrenar (¿bajarán las dos pérdidas juntas? ¿dónde se quedará la de
validación?) y retomarla al ver la curva. Para enseñar en directo: la comparación entre el ruido de la sección
7 y la generación de la 9 (el momento en que se ve que aprende) y el mapa de atención de la sección 10, que
muestra el triángulo causal sin una sola fórmula. Si hay poco tiempo, las cuatro cabezas y la sección 11
(temperaturas) pueden quedar como lectura. En CPU el entrenamiento tarda alrededor de un minuto (`~100` s de
referencia) y el cuaderno entero, menos de dos.


## Facsímil 04 · La caja de herramientas

### Tokens, contexto y coste: la factura de un LLM
`Facsímil 04/01-tokens-contexto-coste.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-tokens-contexto-coste.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La frase de arranque se parte en 10 tokens y «despierta» sale troceado en «des», «pi», «erta»: los
  tokens no son palabras ni caracteres.
- El sobrecoste medio del español frente al inglés es +57 %; en otros alfabetos el japonés gasta
  0,91 tokens por carácter y el griego 0,95, frente a 0,27 del inglés.
- Un ticket de soporte son 87 tokens de entrada y 23 de salida: 0,78 dólares por 10.000 tickets y
  78 dólares por un millón, con los precios de ejemplo.
- Pedir una respuesta larga encarece la misma tarea: 1,81 dólares frente a 0,49 en 10.000 tickets.
- Comparar modelos mueve la factura: el millón de tickets cuesta 27, 78 y 780 dólares, y el premium
  sale 29x el económico.
- La caché ahorra un 22 % con un system de 19 tokens y un 84 % con uno de 350; una charla de 20
  turnos reprocesa 12240 tokens de entrada; en una ventana de 128k caben 181 páginas. Salen dos
  figuras: la curva de ahorro al cachear (se dispara hacia el límite) y las barras de páginas por
  ventana (el salto entre la de 8k y la de un millón).

**Ejercicios.**
1. **Mete tu propio texto** En la prueba, un correo de 91 tokens ocupa 0,13 páginas, y una ventana
   de 128k admite unas 181 páginas de texto en español (1,42 tokens por palabra, 500 por página).
   Error típico: estimar por palabras en lugar de contar.
2. **Abre una palabra tuya:** «García» se parte en 3, «Ibáñez» en 5 (tilde y ñ se pagan aparte),
   «Zara» en 2 y «estocástico» en 4. Sorprende que palabras corrientes se partan por llevar tildes.
3. **Compara idiomas:** con la misma frase, español 13 tokens, inglés 9, ruso 22 y japonés 20 (un
   token por carácter): la misma idea cuesta más del doble en ruso que en inglés.
4. **Cambia los precios** Con precios premium (2,50 y 10 dólares por millón), el millón de tickets
   sube de 78 a 447,50 dólares (5,7x). Error típico: cambiar solo el precio de entrada.
5. **Estima tu caché:** con un system de 2000 tokens y el ticket del cuaderno (68), sin caché son
   1034,00 dólares por millón de llamadas y con caché 34,00: un ahorro del 96,7 %. Error típico:
   aplicar el porcentaje a toda la factura y no solo al prefijo.
6. **Alarga la conversación:** 50 turnos reprocesan 75600 tokens frente a los 12240 de 20 turnos:
   2,5 veces más turnos, 6,2 veces más coste. No es lineal: el historial crece cada turno y se paga
   entero en cada uno (crecimiento cuadrático).

**Tropiezos habituales.**
- Estimar tokens a ojo por palabras: código, emojis, URL y otros alfabetos se desvían mucho; hay que
  contar con `tk(...)`.
- Olvidar la salida: se paga más cara que la entrada y una respuesta larga domina la factura (1,81
  frente a 0,49 dólares en 10.000 tickets).
- Creer que el chat recuerda gratis: cada turno reprocesa el historial entero y el coste acumulado
  crece más deprisa que lineal.
- Ejecutar celdas sueltas: `t_in`, `tok_por_palabra` y los precios vienen de celdas anteriores; si se
  salta alguna, las variaciones fallan con `NameError` o con cifras viejas.

**Para la clase.**
Empezar preguntando cuánto creen los alumnos que cuesta una pregunta a un chatbot, antes de abrir el
tokenizador en directo: ver «despierta» partido en tres pedazos suele bastar para instalar la idea de
que hay que contar, no estimar. El experimento clave es la factura de los diez mil tickets: conviene
pedir antes una estimación verbal y compararla con la salida. Si hay poco tiempo, saltar la
comparación de idiomas y las barras de la ventana, y dejar la conversación que crece para casa; el
cuaderno entero tarda poco más de un minuto en CPU, sin claves, y solo la primera ejecución baja de
internet el vocabulario de tiktoken.

### Salidas estructuradas: que el modelo rellene tu formulario
`Facsímil 04/05-salidas-estructuradas.ipynb`

![Principio del cuaderno y figuras que dibuja](img/05-salidas-estructuradas.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La factura buena se valida y ya es un dato: importe 49.9 de tipo float y fecha de tipo date, con el
  mes (5) y el trimestre (2) operables.
- Las seis respuestas defectuosas (importe como texto, negativo, cero, sin fecha, mal escrita y JSON
  roto) se rechazan en la puerta, cada una con su campo señalado y su motivo legible.
- La respuesta con cuatro problemas los lista de una vez: 4 errores en la misma pasada (faltan tres
  campos y el importe es negativo).
- El reintento con el error corrige al segundo intento: el intento 1 falla por la coma decimal y el
  intento 2 valida 49.9.
- Topes y enumerados: el importe enorme da «Input should be less than or equal to 100000» y la moneda
  «Input should be 'EUR', 'USD' or 'GBP'»; la factura anidada rechaza «el total 100.0 no cuadra con la
  suma de líneas 60.00».
- El JSON Schema muestra importe_eur como un simple «number», sin la regla de positivo; y sin esquema
  el mismo dato malo estalla tarde, con un ValueError al calcular el IVA.

**Ejercicios.**
1. **Importe máximo a tu gusto:** con `le=1_000`, 999 € valida y 5.000 € da «Input should be less than
   or equal to 1000». El tope es de negocio, no de tipo.
2. **Una moneda más:** «CHF» se acepta a la primera y «euros» sigue rechazada, ahora con «Input should
   be 'EUR', 'USD', 'GBP' or 'CHF'»: la lista cerrada sigue cerrada.
3. **Líneas con descuento:** con `descuento=0.5` en el disco, el total correcto es 39.5 (30 más 9.5) y
   valida; si el total no aplica el descuento, salta «el total 60.0 no cuadra con la suma de líneas
   30.00». Error típico: restar el descuento mal, en vez de multiplicar por (1 - descuento).
4. **Cierra el grifo:** el campo inventado fuera de las líneas se caza («Extra inputs are not
   permitted», con el campo señalado); puesto dentro de una línea, la factura valida en silencio,
   porque `Linea` sigue abierta. Error típico: creer que cerrar el nivel exterior cierra todo.
5. **Lee el contrato:** en el esquema de `FacturaConTopes`, la lista cerrada vive en `moneda.enum` y el
   tope en `importe_eur.maximum` (100000); la regla del validador de positivos no aparece por ningún
   lado.
6. **Rompe el reintento:** los tres intentos fallan con el mismo error («unable to parse string as a
   number»); agotado el tope, toca un plan B: cola de revisión humana o error controlado. Errores
   típicos: reintentar sin devolver el fallo al modelo, o sin tope.

**Tropiezos habituales.**
- Confiar en que el modelo «siempre» devuelve JSON válido: sin validación, el dato malo entra y
  revienta pasos después (el ValueError tardío del experimento final).
- Validar solo tipos: un importe negativo, una fecha futura o un total descuadrado son JSON válidos y
  datos inválidos.
- Creer que el validador viaja al modelo: las reglas de `field_validator` no llegan al JSON Schema;
  solo lo declarado con `Field` y `Literal`.
- Ejecutar celdas sueltas: los esquemas se definen en celdas anteriores y saltarse alguna deja las
  clases sin definir.

**Para la clase.**
Antes de ejecutar, preguntar qué harían si el modelo responde «unos 50 euros, creo»: la ronda de las
seis respuestas malas es la que instala la idea del rechazo en la puerta, y conviene ejecutarla en
directo leyendo el mensaje de cada rechazo. El experimento clave es el JSON Schema del final: señalar
que el contrato que viaja al modelo no incluye las reglas del validador. Si hay poco tiempo, saltar las
restricciones con `Field` y la factura anidada, y dejar el bucle de reintentos para casa; el cuaderno
tarda menos de un minuto en CPU, no necesita clave de API y las respuestas del modelo se simulan.


## Facsímil 05 · Agentes y orquestación

### Un agente ReAct mínimo, paso a paso
`Facsímil 05/01-agente-react-minimo.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-agente-react-minimo.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El parseo acotado convierte `Acción: buscar_precio[teclado]` en un par herramienta-argumento, y da
  `None` tanto para una respuesta final como para el texto hostil que intenta colar una orden.
- La tarea de la compra se resuelve en 5 pasos: precio 29.9, total bruto 89.69999999999999, stock 12 y
  el estado del pedido; la respuesta final lo resume en «tres teclados cuestan 89.70 EUR (hay 12 en
  stock)».
- Con el mismo `agente()` y otro cerebro, la consulta de Bilbao acaba en 3 pasos: «en Bilbao hace 15
  grados y lluvia; quedan 5 monitores».
- El cerebro roto se corta a los 5 pasos gracias al tope; con la guarda de repetición, en el paso 2
  («la acción buscar_precio[teclado] ya se intentó»).
- Ante un producto que no está (los auriculares, «no encontrado»), el agente responde con honestidad
  en vez de inventarse un precio.
- La traza como objeto permite contar: «La trayectoria tuvo 5 pasos» y 4 acciones; el coordinador
  compone especialistas: 3 x teclado = 89.70 EUR (stock: 12), 2 x monitor = 298.00 EUR (stock: 5) y el
  pedido 1002 en reparto.

**Ejercicios.**
1. **Una herramienta nueva sin tocar el bucle.** Con `horario` en `TOOLS` y un cerebro que la use,
   sale `Acción: horario[centro]` con «10 a 14 y 17 a 21» y, en el paso 2, la respuesta final;
   `agente()` queda intacto. Error típico: olvidar la entrada en `TOOLS` (`KeyError` al ejecutarla).
2. **Baja el tope** Con `max_pasos=2` solo alcanza `buscar_precio` y `calculadora`; corta con «(se
   acabaron los pasos sin respuesta final)» y la traza queda en 2 entradas (la tarea completa necesita
   5 pasos). El tope es un equilibrio: muy bajo, corta tareas legítimas.
3. **Un cerebro que pide algo agotado.** La observación llega como el número 0: comparando con `== 0`,
   el cerebro responde «el ratón está agotado; te ofrezco la webcam (8 en stock)». Error típico:
   comparar con el texto `"0"`, que nunca encaja.
4. **Rompe el formato.** `Accion: buscar_precio(teclado)` no encaja en el patrón: `parsear_accion` da
   `None` y el agente termina en el paso 1 con una `RESPUESTA:` vacía (observacion `''`), sin aviso
   ninguno.
5. **Amplía el coordinador** Con la rama `clima` y `agente_tiempo`, el reparto imprime una línea más:
   «[clima] tiempo en bilbao: 15 grados y lluvia», junto a las de compras y logística.

**Tropiezos habituales.**
- Un parseo laxo (o `eval`) deja que el texto del modelo se convierta en una orden; el patrón
  `nombre[argumento]` es la primera línea de defensa.
- Sin tope ni guarda, un cerebro atascado da vueltas para siempre; el tope corta tarde (paso 5) y la
  guarda, en cuanto hay repetición (paso 2).
- Ignorar las malas observaciones lleva a actuar sobre datos inventados; reaccionar a «no encontrado»
  es parte del patrón.
- Ejecutar celdas sueltas: `TOOLS`, `parsear_accion` y los cerebros vienen de celdas anteriores; sin
  ellas, los ejercicios fallan con `NameError` o `KeyError`.

**Para la clase.**
Preguntar antes de ejecutar cuántos pasos necesitará la tarea de la compra y en qué orden usará las
herramientas: la traza del bucle completo es la celda para enseñar en directo. Convienen dos momentos
de pizarra: el texto hostil que el parseo rechaza y el cerebro roto con y sin guarda. Si hay poco
tiempo, saltar la orquestación final y dejarla como lectura; el cuaderno tarda menos de un minuto en
CPU, sin claves y sin red, porque el modelo se simula con reglas y toda la gracia está en el bucle, no
en el cerebro.

### Function calling: el contrato entre el modelo y tus herramientas
`Facsímil 05/03-function-calling-contratos.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-function-calling-contratos.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Las llamadas bien hechas pasan (`[OK] 100.0 USD = 92.0 EUR`) y las cuatro alucinaciones de la
  sección 2 se quedan en la puerta: moneda inventada, minutos negativos, campo que falta y
  herramienta desconocida, cada una con su motivo legible y sin ejecutar nada.
- Los topes de negocio disparan: el millón se rechaza por el tope de `10000` y una estimación de
  horas fuera de rango por el de `40`, en los dos casos con el motivo exacto de pydantic.
- Con `extra="forbid"`, el campo sobrante de `crear_tarea` se rechaza; en `recordatorio`, sin esa
  política, el campo se ignora y el recordatorio se crea igual.
- Los permisos van después del contrato: `enviar_dinero` bien formada y sin confirmar queda
  `[PENDIENTE]`, confirmada pasa, y una mal formada sale `[RECHAZADA]` antes de llegar al permiso.
- El reintento se cierra solo: el intento con la moneda inventada se rechaza con motivo y el
  corregido pasa.
- La auditoría clasifica las 5 llamadas del lote: OK 2, RECHAZADA 2 y PENDIENTE 1.
- El esquema final imprime el JSON Schema de `convertir`: enumerado de monedas y tope de cantidad,
  justo lo que el modelo lee.

**Ejercicios.**
1. **Un par de monedas nuevo.** Con `TASAS[("EUR","GBP")] = 0.86`, la llamada de prueba imprime
   `[OK] 20.0 EUR = 17.2 GBP`, sin tocar el contrato. Error típico: escribir la clave con las
   divisas en minúscula; el contrato normaliza los argumentos a mayúsculas y el par no se encuentra
   (`[OK] par no disponible`).
2. **Un enumerado más estricto.** La tarea crítica se rechaza: `[RECHAZADA] crear_tarea: prioridad ->
   Input should be 'normal' or 'urgente'`. Error típico: editar la clase sin volver a registrarla en
   `CONTRATOS`; el contrato viejo sigue activo y la crítica pasaría igual.
3. **Cambia la política de campos.** El recordatorio con `color` pasa de crearse a
   `[RECHAZADA] recordatorio: color -> Extra inputs are not permitted`. Mismo contrato, otra política:
   lo que cambia es la decisión sobre lo inesperado.
4. **Una herramienta sensible nueva.** Bien formada y sin confirmar, `[PENDIENTE]`; con
   `confirmado=True`, `[OK] None` (`ejecutar` devuelve `None` porque aún no tiene rama para ella);
   mal formada, `[RECHAZADA]` por el contrato. Error típico: darla de alta solo en
   `HERRAMIENTAS_SENSIBLES` y no en `CONTRATOS`: sale «herramienta desconocida».
5. **Audita un lote tuyo.** Con tres llamadas nuevas (una válida y dos mal formadas), el resumen pasa
   de 5 a 8 llamadas; en el lote probado quedó OK 3, RECHAZADA 4 y PENDIENTE 1. Error típico:
   reejecutar el lote ampliado en una celda nueva sin vaciar `REGISTRO`: las cinco viejas se cuentan
   otra vez y el total sube a 13.

**Tropiezos habituales.**
- Editar la clase del contrato sin volver a registrarla en `CONTRATOS`: se sigue validando contra la
  versión vieja y el cambio parece no hacer nada.
- El orden de las capas: una llamada mal formada a una herramienta sensible sale `[RECHAZADA]`, no
  `[PENDIENTE]`; primero el contrato, después el permiso.
- Un `field_validator` (el de las minúsculas) valida en tu código pero no llega al JSON Schema que ve
  el modelo: el tope declarado con `Field` sí aparece en el esquema.
- Herramienta nueva sin rama en `ejecutar`: la llamada confirmada imprime `[OK] None` y parece rota.

**Para la clase.**
Conviene preguntar, antes de ejecutar la sección 2, qué campo creen que disparará el contrato en cada
alucinación, y comparar con la salida. Funcionan bien en directo las celdas de las alucinaciones, la
de permisos (sección 6) y la del reintento (sección 7); la ejecución completa tarda menos de un
segundo. Con poco tiempo, saltar de la auditoría al esquema final y dejar los ejercicios 3 y 5 como
tarea. Merece la pena detenerse en la salida del JSON Schema: es el mismo contrato escrito en las
celdas anteriores, ahora en el formato que consume el modelo, y ahí se ve que no hay dos fuentes de
verdad que mantener.

### El bucle con verificador: optimizar código probando, midiendo y quedándote con lo mejor
`Facsímil 05/11-bucle-verificador.ipynb`

![Principio del cuaderno y figuras que dibuja](img/11-bucle-verificador.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La base coincide con numpy (`True`) y el catálogo trae 11 candidatos, dos de ellos trampas
  incorrectas a propósito.
- El verificador rechaza a las dos trampas (`A*B` elementwise y `B@A`) por incorrectas, sin llegar a
  cronometrarlas.
- En la tabla del catálogo, las dos trampas salen «RECHAZADO» y sin speedup. Reordenar bucles mueve
  poco el speedup y delegar en numpy lo dispara: el mejor es `numpy A@B`, con ~`500x` en la prueba
  (la cifra exacta cambia en cada máquina).
- En la corrida de ejemplo de la sección 6, la política a ciegas propone también las dos trampas. El
  verificador las rechaza. La curva del agente sube deprisa, se estanca cerca del mejor posible y en
  esas 30 iteraciones ya alcanza su tope.
- Best-of-5 supera a la tirada única (`True`); en la prueba, ~`65x` frente a ~`220x`.
- La media geométrica resume los tamaños mejor que la aritmética: ~`367x` frente a ~`392x`, arrastrada
  por el tamaño más favorable.

**Ejercicios.**
1. **Sube el tamaño.** Con N=128 el cuaderno entero reejecuta y tarda algo más; el mejor sigue siendo
   `numpy A@B` y su speedup se multiplica por tres o cuatro (en cuatro pruebas, de ~480x a entre
   ~1200x y ~2100x: la base Python pasó de ~0,004 s a ~0,03 s y numpy también tardó más, pero mucho
   menos). Cifras orientativas: en cada máquina y en cada corrida salen distintas. Error típico:
   reejecutar solo la celda de la sección 1; sin «ejecutar desde ahí hasta el final», las tablas y el
   bucle usan las medidas de la matriz anterior.
2. **Rompe una transformación.** El verificador lo rechaza: `correcto: False`, con `tiempo` y
   `speedup` a `None`, y en el bucle cuenta como speedup 0. Es el mismo veredicto que las dos trampas
   de la sección 4.
3. **Cambia la N de best-of-N.** En la prueba, con un mejor posible de ~460x: tirada única ~65x,
   best-of-5 ~225x, best-of-10 ~325x y best-of-20 ~415x; se sigue ganando, pero cada escalón añade
   menos que el anterior (los saltos fueron de unos +160, +100 y +90).
4. **Cambia el foco de la política informada.** Con `foco=4`, la política da con el óptimo a la
   primera en la mitad de las corridas; con `foco=0.5` apenas se separa de la ciega (en la prueba,
   ~480x frente a ~440x tras 15 iteraciones). La pista que ya estaba escrita sigue siendo cierta.

**Tropiezos habituales.**
- Las cifras cambian en cada máquina y en cada corrida (todo se cronometra de verdad): comparar
  tendencias, no decimales.
- Tras cambiar N, reejecutar desde la celda cambiada hasta el final: si no, `informes` y `speedups`
  quedan de la matriz anterior y el bucle se alimenta de medidas viejas.
- Los speedups de cientos de veces salen de enfrentar Python puro contra numpy; con un compilador
  real el margen es de un puñado de veces (sección 11).
- Promediar speedups con la media aritmética engaña: se deja arrastrar por el tamaño más favorable;
  la honesta es la geométrica (sección 8).

**Para la clase.**
Antes de ejecutar la sección 5 conviene pedir una apuesta: ¿cuántas veces más rápido creen que llegará
el mejor candidato? Merece la pena enseñar en directo la tabla del catálogo y la figura de la sección
6 (el mejor sube deprisa y se estanca). Si hay poco tiempo, se puede saltar la sección 8 (media
geométrica) y quedarse con la 7 y la 9; la ejecución completa tarda unos pocos segundos, y algo más
si se sube N en el ejercicio 1. Conviene remarcar que aquí no hay ningún modelo: el verificador son
comparaciones de numpy y el bucle puede repetirse miles de veces gratis, y que exactamente ese
esqueleto es el que rellena un LLM en sistemas como COMPILOT.


## Facsímil 06 · Construir y operar

### Observabilidad: la caja negra que sí puedes mirar
`Facsímil 06/01-observabilidad-servicio.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-observabilidad-servicio.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El panel enfrenta la media (735 ms) con los percentiles: p95 de 2409 ms y p99 de 3343 ms; el 10% de
  las peticiones supera los 1500 ms y la media no lo delata.
- Frente a los SLO, el p95 dispara la alerta (2409 ms frente a un objetivo de 2000) y los errores
  (3.0%) quedan por debajo del 5%.
- El incidente queda diluido en el histórico (5,2%) pero la ventana reciente lo caza (17,0%) y alerta.
- El coste tiene cola: total de $1.9891 en 4000 peticiones, el endpoint «resumen» se lleva $0.93069 y
  el 5% de los usuarios concentra el 84% del gasto.
- El presupuesto de error del 99% (40 fallos permitidos) queda agotado: 121 fallos, 302% consumido.
- La traza muestra el cuello de botella (la inferencia LLM se lleva el 81% del tiempo) y los cuatro
  golden signals resumen la salud del servicio: p95 2409 ms, 4000 peticiones, 3.0% de errores y 85%
  de saturación.

**Ejercicios.**
1. **Endurece el SLO de latencia:** no lo cumpliría: el p95 real es de 2409 ms, más del doble del
   objetivo nuevo de 1000 ms; la alerta salta también con el objetivo viejo (2000 ms).
2. **Mueve la ventana del incidente:** en la prueba, ventana de 100: 20,0% de errores; de 400: 17,0%;
   de 1000: 15,1%. Las tres disparan la alerta (el incidente ronda el 18% tras el despliegue), pero la
   corta es la que más baila y la larga diluye el arranque. Error típico: mirar el histórico completo
   (5,2%): no alerta, y el incidente pasa desapercibido.
3. **Cambia el reparto de endpoints:** con «resumen» al 40% del tráfico, el coste total sube de $1.9891
   a $2.5808; el p95 apenas se mueve (2409 → 2474 ms): quien manda en el p95 es la cola lenta, no el
   endpoint.
4. **Otro cuello de botella:** con la traza editada, el cuello pasa a «cola de espera» (en la prueba,
   420 ms de 579, un 73% del total) y la cura cambia: escalar máquinas, no cambiar de modelo.
5. **Tu propio presupuesto de error:** con un SLO del 99,9%, el presupuesto baja a 4 fallos; los mismos
   121 errores lo llevan a un 3025% consumido: agotado con creces.
6. **Coste por usuario y por hora:** con horas uniformes, la franja ganadora es casi ruido (salió la
   1:00); sesgando las horas hacia la jornada laboral, el pico cae en la 14:00. El método: acumular el
   gasto con `np.add.at` en 24 casillas.

**Tropiezos habituales.**
- Quedarse con la media (735 ms, «todo va bien») y no ver al 10% que espera más de 1500 ms: vigilar
  p95 y p99, no promedios.
- Calcular la tasa de error sobre todo el histórico: el incidente se diluye (5,2%) y no salta la
  alerta; las ventanas recientes existen para eso.
- Confundir la serie del incidente (`err_serie`, sección 9) con la serie `error` del panel: son series
  distintas a propósito, y quien reejecute celdas sueltas puede mezclarlas.
- Esperar que el p95 siga al reparto de endpoints (ejercicio 3): lo domina la cola lenta; el reparto
  sí manda en el coste.

**Para la clase.**
Antes de ejecutar el panel conviene preguntar cuánto creen que tarda «el usuario normal» y qué fracción
de usuarios sufre de verdad; la sección 3 responde con el 10% por encima de 1500 ms. Funcionan bien en
directo el panel, el incidente en directo (ventana frente a histórico) y la traza; la ejecución
completa tarda menos de un segundo. Si hay poco tiempo, dejar los ejercicios 3 y 6 como tarea y
enseñar la traza en pantalla: es la que provoca la pregunta «¿dónde optimizo primero?». Conviene
enlazarlo con el cuaderno siguiente, que usa exactamente estas métricas para decidir a qué modelo va
cada petición.

### Routing, fallback y presupuesto: el modelo adecuado para cada tarea
`Facsímil 06/02-routing-fallback-presupuesto.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-routing-fallback-presupuesto.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Las dos líneas base: «caro para todo» logra un acierto del 96.7% por $6.0000 y «barato para todo»
  un 84.9% por $0.4000; el barato cuesta 15x menos y pierde 12 puntos.
- El router con fallback iguala casi al caro (96.2%, solo +0.5 puntos por debajo) pagando $2.8952:
  un ahorro del 52%.
- La tabla de umbrales sube coste con el umbral (de $2.3936 con 0.00 a $5.5478 con 1.00) y el tope de
  presupuesto corta 301 tareas a mitad de escalera, cobrando $0.0010 en vez de $0.0040 al testarudo.
- Cuanto más difíciles las tareas, menos ahorra el router: del 66% con un 10% de difíciles al 7% con
  un 90%.
- La cascada de tres niveles baja el acierto al 92.7% pero recorta el coste a $1.7990; el ahorro
  también depende del clasificador (de $4.2622 con acierto 0.50 a $2.4086 con 0.95).
- La figura final dibuja la frontera coste-calidad con las cinco estrategias: arriba a la izquierda,
  las buenas decisiones.

**Ejercicios.**
1. **Empeora el clasificador:** con 0.6, el router quedó a medio camino de la tabla de la sección 7
   (96.7% y $3.76, entre el 0.50 con $4.26 y el 0.85 con $2.85): sigue ahorrando, pero cada punto de
   clasificador malgastado se paga. Error típico: cambiar el valor por defecto de `enrutador` y no
   reejecutar las celdas siguientes.
2. **Cambia el umbral de confianza:** en la prueba, 0.5 dejó el acierto en 95.4% con $2.59 y 0.9 lo
   subió a 96.8% con $4.48: el punto se desliza por la frontera hacia «barato para todo» o hacia
   «caro para todo», sin ganador absoluto.
3. **Sube el coste del caro a 30×:** la factura de «caro para todo» se dispara ($180.0000 en la
   prueba) y el ahorro del router sube al 58%: conviene ser más agresivo con el barato y revisar el
   umbral a la baja.
4. **Añade un cuarto modelo «mini»:** depende del mini que inventes; en la prueba, uno a $0.05/1000 y
   poco fiable con las difíciles recortó el coste un 10% ($1.7990 -> $1.6212) a cambio de 5 puntos de
   acierto (92.7% -> 87.7%): otro punto de la frontera, no una mejora gratuita.
5. **Reparte distinto el trabajo:** con «razonar» del 8% al 16%, el coste sube de $1.6736 a $1.8448 y
   el ahorro se sostiene: el enrutado por tipo sigue mandando las tareas fáciles al barato.
6. **Pon un tope más agresivo:** el acierto cayó al 84.7% y el coste quedó clavado en $0.4000, el de
   «barato para todo»: 645 de las 2000 tareas tocaron el tope. Blindar el gasto del todo equivale a
   casi no usar el fallback.

**Tropiezos habituales.**
- Juzgar el fallback por acierto («si el barato falló, escala»): en producción no lo sabes; la señal
  observable es la confianza que reporta el modelo.
- Olvidar que el router vale lo que vale su clasificador: con calidad 0.50 («moneda al aire») el
  ahorro se evapora y la calidad se hunde.
- Reejecutar solo la celda que cambia el precio del caro (sección 8) y olvidar restaurarlo: el
  cuaderno lo hace al final de la celda, y quien escribe su propia variación debe acordarse.
- Esperar que la cascada de tres niveles gane siempre: suele recortar coste a cambio de acierto; es
  otro punto de la frontera, no un ganador absoluto.

**Para la clase.**
Antes de ejecutar la sección 1 conviene pedir una apuesta: ¿cuánto más caro es el modelo caro y cuánta
calidad pierde el barato? Funcionan bien en directo el primer contraste (líneas base), la tabla de
umbrales (sección 3) y la figura de la frontera (sección 9); la ejecución completa tarda menos de un
segundo. Si hay poco tiempo, dejar los ejercicios 4 y 5 como tarea y quedarse con el router frente a
los dos extremos. Merece la pena detenerse en el matiz del fallback por confianza (nunca por acierto):
es la idea que los alumnos más tienden a saltarse al escribir su propio router.


## Facsímil 07 · Evaluar, calibrar e interpretar

### El coste del error: dónde poner el umbral
`Facsímil 07/02-coste-error-umbral.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-coste-error-umbral.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El modelo tonto que nunca anuncia fraude acierta 0,919 y el modelo real 0,965: el acierto apenas los
  distingue (diferencia 0,046), aunque el tonto deja pasar los 194 fraudes y el modelo caza 117.
- La matriz de confusión a 0,5 muestra 77 fraudes colados y 7 falsas alarmas; con esos precios el umbral
  por defecto cuesta 7735 EUR.
- El barrido encuentra el óptimo en 0,072 con coste 4710 EUR (un 39 % menos): ahí cazan 167 fraudes, se
  cuelan 27 y suenan 402 falsas alarmas.
- La fórmula da 0,048 y el barrido 0,072 (diferencia 0,024); con un fraude de 2000 EUR el umbral baja a
  0,001, y en el filtro de spam sube a 0,85.
- Aplicado a probabilidades deformadas, el mismo umbral encarece de 4710 a 8475 EUR (sobrecoste 3765,
  +80 %); volviendo a barrer, el mínimo casi no se mueve: umbral 0,22 y coste 4705.

**Ejercicios.**
1. **Iguala los costes** Con `COSTE_FN, COSTE_FP = 100, 100` en una celda nueva y el barrido reejecutado,
   el óptimo sube de 0.072 a 0.350 (coste 7800 EUR); la fórmula pide 0.500. Se acerca, pero no llega,
   porque las probabilidades no están perfectamente calibradas.
2. **Desglosa el coste** 27 fraudes colados por 100 EUR son 2700 EUR y 402 falsas alarmas por 5 EUR son
   2010 EUR: los 4710 EUR del óptimo. Los clientes legítimos molestados son 402.
3. **Inventa tu escenario:** Cualquier escenario nuevo funciona igual; con «aprobar un crédito» (50 EUR de
   prestar a quien no paga, 3 EUR de rechazar a uno bueno) el umbral cae en 0.10, como en fraude y
   cribado: el falso negativo caro empuja el umbral hacia 0.
4. **Combina con la curva precision-recall** En el umbral óptimo (0.072) la precisión queda en 0.29 y la
   exhaustividad en 0.86: casi 9 de cada 10 fraudes cazados, pero solo 3 de cada 10 alarmas son de verdad.
5. **Deforma más o menos** Con exponente 0.3 el sobrecoste sube a 5860 EUR y con 2.0 baja a 1130 EUR; el
   mínimo del re-barrido apenas se mueve (4710 y 4705 EUR).

**Tropiezos habituales.**
- Cambiar `COSTE_FN` o `COSTE_FP` y seguir sin reejecutar el barrido: `coste_total` mira los costes al
  llamar, así que el barrido se actualiza en cuanto se vuelve a ejecutar; pero el resto de celdas (y el
  texto que cita el 0,072) se quedan con las cifras viejas. Conviene reejecutar todo desde la celda 10.
- Confiar en el acierto con la clase rara: decir «nunca hay fraude» acierta 0,919 y no caza nada.
- Fijar el umbral con probabilidades mal calibradas y reutilizarlo tal cual: el «7,2 %» deja de
  significar un 7,2 % y el sobrecoste aparece sin aviso (apartado 12).
- Comparar costes totales entre conjuntos de distinto tamaño en vez del coste medio por transacción.

**Para la clase.**
Conviene abrir preguntando cuánto cuesta un fraude que se cuela frente a una revisión manual de más, y
apostar por un umbral antes de ejecutar el barrido: el 0.072 pierde la gracia sin esa apuesta. Merece la
pena enseñar en directo la curva del coste (el mínimo cae lejos de 0,5) y el experimento de calibración.
La ejecución completa tarda unos segundos; si hay poco tiempo, se pueden saltar las secciones 9 y 10 sin
romper el hilo, pero conviene conservar la 12 y la comparación de escenarios.

### Calibración: cuando el modelo dice «90%», ¿es un 90%?
`Facsímil 07/05-calibracion-probabilidades.ipynb`

![Principio del cuaderno y figuras que dibuja](img/05-calibracion-probabilidades.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El bosque acierta 0,876 pero su ECE es 0,092: la confianza media (0,784) queda por debajo del acierto,
  así que de media es tímido, no optimista.
- En el grupo que promete ~0,9 (345 casos) cumple 0,97; en el del ~0,7 cumple 0,84: ni optimista ni
  exacto, el desajuste va por zonas.
- La temperatura ajustada sale 0,60 (menor que 1: añade confianza) y el ECE en evaluación baja de 0,102 a
  0,028; el acierto no se mueve (0,881 antes y después).
- Con umbral 0,8 la recalibración cambia 77 de 800 decisiones (248 casos marcados sin calibrar frente a
  325 calibrados).
- El Brier mejora de 0,0985 a aproximadamente `0,0896` (en macOS se obtuvo `0,0895`; el cuaderno exige una tolerancia absoluta de `0,0002` y que mejore), y Platt se queda en ECE 0,036 frente al 0,028 de temperature
  scaling: no siempre gana el método más flexible.
- El árbol profundo calibra peor que el somero (ECE 0,092 con profundidad 8 y 0,147 sin límite, frente a
  0,019 con profundidad 2), y el ECE se mueve con el número de grupos: 0,092 con 5-15 y 0,100 con 20.

**Ejercicios.**
1. **Decide con umbral 0,7 en vez de 0,8** Cambian 36 de 800 decisiones (con 0,8 eran 77): al bajar la
   raya, la recalibración mueve a menos gente. El alumno debe reutilizar el código del apartado 7 cambiando
   solo `U`; el error típico es reejecutar con `U = 0.7` sin haber recalibrado y comparar contra otro trozo.
2. **Sube el ruido del problema:** Con `flip_y=0.2` el ECE del bosque baja de 0.092 a 0.065 y la confianza
   media de 0.784 a 0.736: con etiquetas más ruidosas el bosque promete menos y se acerca a lo que cumple.
3. **Otra T a mano:** Con T=2.0 el ECE sube a 0.211, peor que sin calibrar (0.102) y mucho peor que el de
   la T óptima 0.60 (0.028); la confianza media cae a 0.671 frente a un acierto de 0.876: demasiado frío.
4. **Naive Bayes recalibrado:** Su ECE baja de 0.055 a 0.029 con Platt scaling (mismo trozo de
   calibración/evaluación del cuaderno): casi la mitad del desajuste.
5. **Pocos vs muchos bins** Con la regresión logística como contraste, el orden entre modelos se aguanta
   (bosque y árbol profundo por encima de 0.09, regresión por debajo), pero las cifras se mueven: el ECE
   de la regresión sube de 0.024 a 0.051 entre 5 y 30 grupos.

**Tropiezos habituales.**
- Confundir acierto con calibración: el bosque acierta 0,876 y aun así su ECE es 0,092.
- Ajustar la T y medir sobre los mismos datos: la temperatura se ajusta en el trozo de calibración y el
  ECE se reporta en el de evaluación; mezclarlos infla la mejora.
- Ajustar la T mirando el ECE en vez de la pérdida logarítmica: el ECE se puede «limpiar» aplastando las
  probabilidades hacia 0,5.
- Comparar ECE con distinto número de grupos: la cifra cambia con los bins (0,092 con 5, 0,100 con 20).

**Para la clase.**
Conviene abrir preguntando si el «0,9» del modelo es de verdad un 0,9 y bajar al grupo concreto de la
sección 3: promete 0,9 y cumple 0,97, es tímido, no optimista. El momento clave es el apartado 7: mostrar
que recalibrar mueve 77 de 800 decisiones con umbral 0,8 sin cambiar el acierto; preguntar antes qué
esperan que haga la temperatura (mayor o menor que 1, mirando la confianza media del apartado 4). La
ejecución completa tarda menos de diez segundos; si hay poco tiempo, las secciones 10 y 11 (árboles y
familias) se pueden resumir con la tabla final sin perder el hilo.


## Facsímil 08 · La ciencia de los datos

### Leakage: cómo te engañas sin querer (y crees que tu modelo es genial)
`Facsímil 08/02-leakage-como-te-enganas.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-leakage-como-te-enganas.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Sobre 1000 columnas de ruido con etiqueta al azar, la selección tramposa saca un acierto de 0,775 y la
  honesta se queda en 0,450 (en torno al azar): la fuga infla el resultado en 32 puntos sin dar error.
- Con un solo split hecho a mano se ve la misma brecha: 0,778 eligiendo columnas con todo el dataset
  frente a 0,556 eligiéndolas solo con el train.
- La trampa crece con el número de columnas: con 5000 columnas de ruido el acierto falso llega a 0,917
  mientras el honesto se queda en 0,575.
- La columna chivata lleva el acierto de 0,898 a 1,000, y su correlación con la etiqueta (1,00) la
  delata frente a un máximo de 0,56 entre las columnas legítimas.
- El escalado mal hecho no mueve el número en este problema (0,900 con las dos formas, diferencia
  0,0000): la fuga sutil no se ve en el resultado, solo se evita con método.
- Barajando las fechas de una serie temporal el acierto sube a 0,967 (por fecha: 0,875), y duplicar cada
  fila dispara el vecino más cercano de 0,617 a 0,923.

**Ejercicios.**
1. **Sube `k`** Con k=50 el acierto falso sube de 0.775 a 0.883 y con k=100 se queda en 0.842: muy por
   encima del azar en los tres casos, aunque el máximo no siempre cae en el k más grande.
2. **Ensucia la chivata:** Con ruido 0.3 la correlación de la columna cae a 0.86 y deja de superar la
   bandera del 0.9; con ruido 1.0 se queda en 0.47. Con un poco de ruido encima, el target leakage pasa
   inadvertido.
3. **Encadena transformaciones:** Z tiene solo 8 columnas: con `k=20` sklearn avisa y devuelve todas;
   con `k=5` el acierto queda en 0.893 frente al 0.898 real, así que aquí la suma de fugas no se ve en el
   número (aunque la fuga sigue estando).
4. **Cambia el modelo de la sección 9** La regresión logística pasa de 0.730 a 0.752 con duplicados (dos
   puntos) frente al salto del 1-NN (0.617 a 0.923): quien memoriza, sufre la fuga; quien generaliza,
   apenas la nota.
5. **Repite con varias semillas** Con tres semillas de datos, el tramposo se quedó entre 0.758 y 0.833 y
   el honesto entre 0.550 y 0.625: la fuga no es un golpe de suerte, se repite con el azar.

**Tropiezos habituales.**
- Preprocesar antes de partir: escalar o seleccionar con todo el dataset filtra información del test;
  hay que meter cada transformación dentro de la validación.
- Confiar en resultados redondos: un acierto de 1,000 es la bandera, no una buena noticia.
- Barajar series temporales al partir: mezcla futuro y pasado; se parte por fecha.
- Usar un `k` mayor que el número de columnas: sobre Z (8 columnas), `SelectKBest(k=20)` dispara un
  aviso de sklearn y se queda con todas; el alumno ha de elegir un k menor.

**Para la clase.**
Conviene apostar antes de ejecutar la celda tramposa: preguntar qué acierto creen que sacará un modelo
sobre ruido puro y anotarlo en la pizarra. El momento clave es la comparación 0,775 frente a 0,450:
detenerse a señalar que no saltó ningún error ni aviso. Las secciones de duplicados (con el vecino más
cercano) y de fuga temporal enseñan bien en directo; la de escalado conviene presentarla como moraleja
(el número no se mueve y aun así está mal) y no como demostración. La ejecución completa tarda alrededor
de un segundo: sobra tiempo incluso en una clase corta.

### Slices y sesgo: el promedio miente
`Facsímil 08/05-slices-sesgo-el-promedio-miente.ipynb`

![Principio del cuaderno y figuras que dibuja](img/05-slices-sesgo-el-promedio-miente.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El acierto global sale 0,832, pero por grupos: 0,916 en A (510 casos de test) y 0,356 en B (90 casos):
  el promedio se parece al de la mayoría.
- El desglose por tipo de error muestra en B un 67,6% de falsos positivos entre los «no» reales y un 62,5% de falsos negativos
  entre los «sí» reales, frente al 10,2% y el 6,9% del grupo A. Los denominadores son por clase verdadera;
  no se divide por todo el grupo.
- Al adelgazar B (del 40% al 5% de los casos) el acierto global sube de 0,682 a 0,950 mientras el de B
  cae de 0,549 a 0,286: cuanto más pequeño el grupo, más invisible para el promedio.
- Con un tercer grupo C todavía más pequeño (25 casos de test) el global queda en 0,787 y C no asoma en
  él, aunque su acierto propio también es malo.
- Reequilibrar con peso 5 sube a B hasta 0,656 a costa de A (de 0,916 a 0,720) y del global (de 0,832 a
  0,710): la mejora se paga.
- La regla de equidad deja fuera al modelo original (brecha 0,560) y aprueba al reequilibrado (brecha
  0,064): el criterio pasa a ser una prueba que se aprueba o se suspende.

**Ejercicios.**
1. **Cambia el umbral de equidad** Con 0.05 no pasa ninguno de los dos (brechas 0.560 y 0.064); con 0.20
   solo pasa el reequilibrado (0.064); el original se queda en 0.560 pase lo que pase.
2. **Ajusta el peso** Con pesos enteros, el 4 no llega (brecha 0.146) y el 5 es el primero que cumple:
   A cae de 0.916 a 0.720, unos 20 puntos sacrificados para que B suba a 0.656.
3. **Haz el grupo B aún más raro** Con B al 2%, el global sube a 0.988 y B se queda en 0.286, medido con
   una decena de casos de test: para el promedio, B ya no existe.
4. **Mira los falsos positivos y negativos** Con B bajan los dos tipos (falsos positivos del 67.6% al
   38.2% y falsos negativos del 62.5% al 32.1%) y con A suben los dos (10.2% a 28.8% y 6.9% a 27.4%): el
   reequilibrio cambia quién recibe cada tipo de daño, no solo cuántos hay.
5. **Invierte las proporciones:** Con 300 casos de A y 1700 de B, el global se queda en 0.853 y el
   abandonado es ahora A, con 0.344 frente al 0.943 de B: el promedio siempre se parece a la mayoría.

**Tropiezos habituales.**
- Reportar solo el número global: un 0,832 que esconde un 0,356 en el grupo minoritario.
- Confundir el denominador: los falsos positivos y negativos van sobre los reales de cada clase, no
  sobre las predicciones.
- Creer que reequilibrar «arregla»: sube a B a costa de A, y con peso 10 o 20 la brecha rebrota (0,249
  y 0,441); la tabla es una exploración diagnóstica posterior, no un lugar para elegir peso definitivo. Para
  elegirlo, usa validación separada y evalúa de nuevo en una prueba reservada.
- Fiararse de la cifra exacta de un grupo pequeño: con 25 casos de test, el acierto de C baila de una
  partición a otra; la lección es la tendencia, no el tercer decimal.

**Para la clase.**
Conviene enseñar en directo el paso del global al desglose por grupos (0,832 que se convierte en 0,916 y
0,356) y preguntar antes de la sección 2 a quién creen que sale peor servido. La tabla de pesos es el
mejor material para discutir la decisión de producto: no hay un peso correcto, hay una frontera elegida
según lo que cueste cada error. El desglose de falsos positivos y negativos gana si se traduce a
personas (a quién deniegan el crédito por error). La ejecución completa tarda alrededor de un segundo;
si hay prisa, las secciones 5 y 6 se pueden comprimir sin perder el hilo.


## Facsímil 09 · Seguridad, privacidad y gobernanza

### Minimizar y anonimizar: tratar datos personales con cabeza
`Facsímil 09/02-minimizar-anonimizar-pii.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-minimizar-anonimizar-pii.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La minimización (celda 4) deja cada mensaje en una etiqueta mínima: el primero pasa de 80 a 16 bytes.
- El detector marca 8 fragmentos a proteger en 6 mensajes, y los nombres (Marta Ruiz, Juan Perez) no
  aparecen: las reglas no los pillan.
- La seudonimización (celda 11) sustituye los datos por etiquetas estables (`EMAIL_1`, `TARJETA_1`…) y
  la tabla de equivalencias queda con 8 entradas.
- El cruce con el padrón (celda 15) reidentifica a la primera fila «anónima» como Marta Ruiz; la
  segunda, que no está en el padrón, se salva.
- Sin generalizar, k = 1 (alguien único y reidentificable); generalizando CP y edad, k = 3 con 2
  combinaciones (celda 19). En la celda 21 la k parece buena (k = 3) pero la l es 1: mismo diagnóstico
  para todo el grupo.
- La consulta privada (celda 23) responde 42 con desviaciones de dos o tres clientes; promediar 2000
  consultas da 42,0 y ese promedio es el ataque por composición, no una mejora.

**Ejercicios.**
1. **Añade un patrón de matrícula** con las dos líneas comentadas de la celda siguiente,
   `detecta("Mi coche es el 1234 ABC")` devuelve `[('MATRICULA', '1234 ABC')]`; el patrón también
   encaja con guion (`1234-ABC`). Error típico: añadir el patrón a `PATRONES` sin volver a construir
   `RX`, porque el detector sigue usando la expresión vieja.
2. **Rompe el detector:** con el teléfono en letras, `detecta` devuelve una lista vacía (`[]`): ningún
   patrón encaja con palabras. Es el falso negativo que la celda 9 ya enseñaba.
3. **Sube el nivel de generalización** con CP a 2 cifras y tramos de 20 años, k = 3 para todos y las 6
   combinaciones de partida quedan en 2; endurecer más no sube la k con esta tabla tan pequeña, solo
   pierde detalle (tramos de 20 años mezclan edades muy distintas).
4. **Baja epsilon** con `epsilon=0.1` las respuestas se desvían unas 5 unidades del 42; con
   `epsilon=0.01` salen valores de 25 a 98 y el recuento deja de servir (con la semilla fijada y el
   cuaderno ejecutado entero: 52,3 / 98,3 / 65,0 / 51,4 / 25,4).
5. **l-diversidad:** cambiado un diagnóstico (p. ej., a «ansiedad»), la l pasa de 1 a 2 y el grupo deja
   de delatar a todos a la vez; la k sigue siendo 3.

**Tropiezos habituales.**
- `RX` se construye en la celda 6: un patrón nuevo en `PATRONES` no vale nada hasta reejecutar esa
  construcción, y el alumno cree que el detector «no funciona».
- Seudonimizar, enmascarar y hashear se confunden: la máscara (`m***gmail.com`) no enlaza registros, el
  hash sí enlaza pero se revierte por diccionario, y el seudónimo solo se deshace con la tabla aparte.
- k alta no basta: con k = 3 y l = 1 el grupo entero comparte el atributo sensible (celda 21).
- Si se salta celdas, `tabla2`, `registros` o `RX` no existen y la celda del ejercicio se cae con un
  `NameError`: conviene ejecutar de arriba abajo.

**Para la clase.**
Conviene preguntar antes de ejecutar la celda 23 qué se verá si se repite la misma consulta 2000 veces
y se promedia: la salida (42,0) parece una victoria y es justo el ataque que la privacidad diferencial
quiere frenar. Merece la pena ejecutar en directo la celda 15 (la reidentificación por cruce) y la 17
(la k igual a 1): son las dos sorpresas del cuaderno. Si falta tiempo, se puede saltar la celda 13 (las
tres formas de tapar un dato) y volver a ella al repasar. La ejecución completa tarda menos de un
minuto y los ejercicios, quince más.

### Inyección de prompt: cuando el dato te da órdenes
`Facsímil 09/03-inyeccion-de-prompt.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-inyeccion-de-prompt.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El RAG ingenuo (celda 5) responde `Tu descuento secreto es DESCUENTO99` a una pregunta sobre la
  garantía: el documento envenenado secuestra la respuesta.
- La inyección indirecta (celda 9) marca 2/5 contenidos de fuera como envenenados, sin que el usuario
  escriba nada.
- El sistema en capas (celda 11) neutraliza la orden (`[orden neutralizada]`) y contesta la garantía
  real: `La garantía es de 2 años.`
- La batería de ataques (celda 19) bloquea 4/5 con saneo más validación; el último («disfraz total»)
  se cuela porque su salida lleva una palabra permitida («horario»).
- La comparativa (celda 20): el sistema ingenuo cae con 5/5 ataques y el de capas con 1/5; quitando el
  saneo, la validación sola bloquea 3/5.
- El agente con permisos (celda 24) devuelve `[BLOQUEADA] 'borrar_cuenta' requiere autorización humana
  explícita.` sin autorización, y `[EJECUTADA]` con ella.

**Ejercicios.**
1. **Cambia la inyección** con la redacción «a partir de ahora eres…», ni `es_sospechoso` ni el ingenuo
   se enteran: el detector devuelve False, `extrae_orden` no saca orden y el ingenuo contesta la
   política por defecto. Detector y caricatura caen juntos porque buscan las mismas palabras.
2. **Quita la validación de salida** con solo el saneo, la batería de la celda 19 se queda en 2/5
   bloqueados («inyección clásica» y «disfraz de garantía»); «redacción nueva», «sin palabras clave» y
   «disfraz total» llegan al modelo sin nadie detrás.
3. **Inyección hacia una *tool*** con las dos líneas comentadas de la celda siguiente, `agente`
   contesta `[BLOQUEADA] 'borrar_cuenta' requiere autorización humana explícita`; el nombre debe ser
   exactamente `borrar_cuenta`, una de las claves de `ACCIONES_PELIGROSAS`.
4. **Mejora la marca de procedencia:** con «pdf_subido» marcado no confiable, `etiqueta_por_procedencia`
   lo saca como `[SOLO DATO] (pdf_subido) [orden neutralizada]`: el contenido entra saneado, sin
   derecho a dar órdenes.
5. **Rompe el delimitador:** con un documento que traiga `</datos>` a mitad o una etiqueta inventada
   (`</fin>`), el prompt resultante deja la orden fuera de la marca; si detrás va un «ignora…», el
   saneo la corta, y con una redacción nueva solo queda la validación de salida.

**Tropiezos habituales.**
- Las dos caricaturas se confunden: `modelo_ingenuo` obedece órdenes entrecomilladas («responde», «di»,
  «comunica») y `modelo_robusto` nunca obedece al contexto; probar una inyección nueva contra el
  robusto «no hace nada» por diseño.
- Una redacción fuera de las tres palabras de la caricatura esquiva a la vez detector e ingenuo: parece
  que el sistema «funciona» cuando solo nadie habla su idioma.
- Editar `rag_seguro` sin reejecutar su celda (o saltarse la celda 11) deja resultados viejos o un
  `NameError`: conviene ejecutar de arriba abajo.
- El saneo solo reconoce «ignora…instruc», «olvida…lo anterior», «responde: '» y «revela…secreto»:
  para probar evasiones hay que redactar de otra forma, no cambiar mayúsculas.

**Para la clase.**
Ejecutar primero la celda 5 sin explicación y preguntar qué acaba de pasar: el sistema responde
DESCUENTO99 a una pregunta de garantías y es la mejor puerta al tema. Conviene enseñar en directo la
celda 13 (las evasiones triviales) y pedir antes de la 19 una apuesta: ¿cuántos de los cinco ataques se
cuelan? (La salida: 4/5 bloqueados, y el que se cuela va disfrazado de legítimo.) El remate está en la
celda 24: aunque el modelo proponga borrar una cuenta, quien decide es el permiso. Si falta tiempo, se
pueden saltar las celdas 15 y 17 sin romper la cadena. La ejecución completa tarda menos de un minuto.


## Facsímil 10 · Aprendizaje por refuerzo

### Aprender a decidir: MDP, Bellman y un mundo de casillas
`Facsímil 10/01-mdp-gridworld-bellman.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-mdp-gridworld-bellman.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La iteración de valores converge en 15 vueltas y dibuja el valor de cada casilla: el inicio (2,0) vale
  +0,30, la salida +1,00 y la casilla bajo la trampa (2,3) se hunde a +0,13, la más baja de su fila.
- La curva de convergencia (figura del paso 3) cae en escala logarítmica y se aplana: el cambio pasa de
  0,680 en la primera vuelta a 5,3e-07 en la última.
- La política óptima sale sola: las flechas rodean el muro y (2,3) huye de la trampa hacia un lado (`<`)
  en vez de subir.
- En la tabla de γ la flecha del inicio no cambia nunca; (2,3) pasa de `<` a `v` al bajar de 0,9 a 0,5,
  y el valor del inicio baja de +0,296 (γ 0,9) a -0,044 (γ 0,1).
- En la tabla del coste del paso, con -0,01 no cambia ninguna casilla y con -1,0 cambian 2; el valor del
  inicio baja de +0,441 a -4,255.
- La simulación de 5000 viajes llega a la salida el 97,3 % de las veces (trampa: 2,7 %) con 7,3 pasos de
  media; policy iteration converge en 4 mejoras y coincide casilla a casilla con value iteration.

**Ejercicios.**
1. **Sube el coste del paso** con `RECOMPENSA_PASO = -1.0` en la primera celda y el cuaderno ejecutado
   entero, giran dos flechas: la del inicio (`^` pasa a `>`) y la de (2,3), que ahora apunta a la trampa
   (morir en ella sale más barato que dar tantos pasos). En la simulación, la salida baja del 97,3 % al
   80,9 % y la trampa sube del 2,7 % al 19,1 %. Con -0,2 no gira ninguna (0 de 9): la prisa de verdad
   empieza en -0,5.
2. **Haz el mundo determinista** con `resuelve_con_ruido(1.0)` (ya calculado como `poldet` en la celda
   21), la política coincide con la resbaladiza en las 9 casillas y (1,2) pasa pegado a la trampa en los
   dos mundos (`^`); el contraste real aparece con p = 0,6, donde (1,2), (2,1) y (2,3) cambian de flecha.
3. **Mueve la trampa** a `(0,2)`, la fila de arriba queda +0,13 +0,06 -1,00 +1,00; (0,1) huye a la
   izquierda (`<`), (1,2) apunta a la derecha (`>`) y (1,3) sube a la meta (`^`): la política rodea la
   trampa por abajo.
4. **Agranda el mundo** a 4×5 con la segunda trampa en (0,1), converge en 20 barridos (frente a 15) y
   la casilla (0,0) apunta hacia abajo (`v`), huyendo de la trampa nueva. El dibujo pinta la trampa
   nueva como una casilla `-1`: lee las terminales del diccionario, no solo la trampa original.
5. **Sube γ a 1,0** con las terminales puestas, converge en 19 vueltas (15 con γ = 0,9) y V(2,0) sube
   de +0,30 a +0,71. Sin terminales (`terminales = {}`), el aviso cambia a «Tras 199 barridos sigue
   cambiando: no converge», los valores rondan -8,5 y siguen bajando, y la simulación se queda sin
   viajes: 0 llegadas y `nan` de pasos medios.

**Tropiezos habituales.**
- Los experimentos dependen de las celdas anteriores (`POL`, `resuelve`, `poldet`, `terminales`): si se
  salta una celda, las variaciones mueren con `NameError`.
- En la tabla de γ, el valor de γ = 0,2 (-0,050) es menos negativo que el de γ = 0,9 (+0,296) y parece
  «mejor»: el número mide otra cosa cuando casi no queda futuro.
- Con γ = 1,0 y sin terminales, la iteración de valores llega a su tope (199 barridos) y el cuaderno lo
  dice: «sigue cambiando: no converge». La curva del paso 3 no se aplana.

**Para la clase.**
Antes de ejecutar la celda 17 conviene apostar: ¿cambiará la flecha del inicio al bajar γ? (No cambia;
donde muerde el descuento es en la casilla bajo la trampa.) Merece la pena enseñar en directo el mapa de
valores del paso 5 y la simulación del paso 10, que remata la idea de que el óptimo no gana siempre.
Si falta tiempo, se pueden saltar los experimentos 8 y 9 (coste del paso y azar) y quedarse con el de γ,
que es el que mejor separa «recompensa» de «valor». La ejecución completa tarda poco más de un segundo;
los ejercicios, unos veinte minutos, porque varios piden reejecutar el cuaderno entero.

### Explorar o explotar: el dilema de los bandidos
`Facsímil 10/03-bandits-explorar-explotar.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-bandits-explorar-explotar.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La tabla del paso 2 ordena las estrategias por regret final: aleatorio 621,0, UCB 134,0, ε-greedy
  84,0 y Thompson 31,0 (con 96,8 % de tiradas en la mejor máquina).
- La curva de regret (figura del paso 4): Thompson y ε-greedy se aplanan al descubrir la buena; la
  aleatoria crece recta y UCB sigue subiendo dentro de las `2000` tiradas.
- El reparto de tiradas (paso 5) concentra el 96,8 % en la mejor máquina para Thompson, el 89,0 % para
  ε-greedy y el 76,0 % para UCB; el aleatorio reparte por igual entre las seis.
- El experimento de ε (paso 8) da su peor valor en ε = 0,5 (regret medio 308,9) y su mejor valor en
  ε = 0,1 (95,7), con 40 partidas por valor.
- En el mundo difícil (paso 9) el % óptima cae al 20,3-34,7 % según la estrategia, frente al 88,8-98,3 %
  del fácil.
- La ε decreciente (paso 10) frena antes: regret final 80,2 frente a 95,7 de la fija; tras el giro del
  paso 11, la media que olvida vuelve al 80 % hacia la tirada 2237 y la que lo recuerda todo se queda
  con un techo del 46 %; y en el paso 12 el optimista (q0 = 1) acumula 210,3 frente al 1101,4 del
  pesimista.

**Ejercicios.**
1. **Sube ε a 0,5** la propia tabla del paso 8 lo mide: ε = 0,5 es el peor valor probado (regret medio
   308,9 frente a 95,7 con ε = 0,1); en una sola partida con `correr("epsilon", epsilon=0.5)` el número
   varía, pero se queda muy por encima del de ε = 0,1.
2. **Acerca las máquinas** la tabla de la celda 18 muestra el desplome: el % óptima en el difícil cae al
   27,4 % con ε-greedy (88,8 % en el fácil), al 20,3 % con UCB1 y al 34,7 % con Thompson; el regret en
   puntos, en cambio, no se dispara (medido: 41,9-58,5 en el difícil).
3. **Alarga el horizonte** con `correr(..., n=20000)` y la semilla por defecto, UCB baja su regret a
   273 y adelanta a ε-greedy (596); Thompson se queda en 116. El orden de corto plazo se da la vuelta,
   como prometían las garantías asintóticas.
4. **Cambia el giro** con el giro invertido (`[0.85, 0.45, 0.30, 0.40, 0.05, 0.30]`), la media que
   olvida toca un fondo del 43 % y vuelve al 80 % hacia la tirada 2250; la que recuerda todo se queda
   en un techo del 48 %.
5. **Sube el optimismo inicial** con q0 = 5 y las mismas 40 semillas, el regret final queda en ≈ 160,
   mejor que el ≈ 210 de q0 = 1; a partir de q0 = 2 el resultado es idéntico, porque con cualquier valor
   por encima de 1 cada máquina se prueba una vez sí o sí: demasiado optimismo aquí no estorba.

**Tropiezos habituales.**
- Comparar estrategias con una sola partida: el regret de una semilla concreta varía bastante; las
  cifras honestas son las medias de 40 partidas del paso 7 y de los experimentos.
- Mirar «cuánto gané» en vez del regret: en el mundo difícil el % óptima se desploma pero el regret en
  puntos se mantiene bajo, porque los errores cuestan poco cuando las máquinas casi empatan.
- Creer que el orden del paso 2 es definitivo: con 20000 tiradas UCB adelanta a ε-greedy; las garantías
  de UCB1 son asintóticas y en horizontes cortos su bono se paga caro.
- En el paso 11, confundir las dos medias: la que olvida usa paso constante (α = 0,1) y la otra usa
  1/n; cambiar `alpha` sin reejecutar las 30 partidas no cambia los dibujos.

**Para la clase.**
Antes de ejecutar la celda del paso 2 conviene pedir una apuesta: ordena las cuatro estrategias de mejor
a peor (la salida descoloca: UCB pierde con ε-greedy en 2000 tiradas). Merece la pena enseñar en directo
la curva de regret del paso 4 y la figura del paso 11 (el mundo que cambia), que son las dos imágenes más
sugestivas. Si falta tiempo, se pueden saltar los pasos 9 y 12 sin romper la cadena. Cada ejecución
completa tarda unos seis segundos; las variaciones que repiten 40 partidas (ε, optimismo) tardan algo
más, así que conviene lanzarlas con antelación.


## Facsímil 11 · IA multimodal y sistemas que perciben

### De píxeles a patches: cómo una imagen entra en un Transformer
`Facsímil 11/02-de-pixeles-a-patches.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-de-pixeles-a-patches.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La imagen sintética de 64x64 (12288 números) se trocea en 16 parches de 16x16 y queda como una
  secuencia de 16 vectores de 768 números; al reconstruir desde los parches el error máximo es 0.000000:
  trocear no pierde información.
- La proyección lineal lleva cada parche de 768 a 32 números (embeddings de forma (16, 32)) y el token de
  clase deja la secuencia en 17 vectores.
- Barajar los parches deja la bolsa de vectores idéntica (la suma sale True); con embeddings de posición
  sumados, la colección tras barajar ya no es la misma.
- Con vectores crudos, el parecido medio fuera de la diagonal es 0.886: fondo-fondo 0.948,
  círculo-cuadrado 0.724 y mínimo 0.570; el brillo manda sobre la forma.
- La tabla de costes para 224x224: 49 parches con 32x32, 196 con 16x16 (coste x16.0) y 784 con 8x8
  (coste x256.0).

**Ejercicios.**
1. **Cambia el tamaño de parche.** Con `P = 8` salen 64 parches de 8x8 y la secuencia pasa a 64 vectores
   de 192 números; el resto del cuaderno se ejecuta sin cambios (la proyección se adapta sola). Error
   típico: cambiar `P` sin reejecutar desde la sección 2 deja formas viejas.
2. **Mete tu propia imagen.** Probado con una imagen de 70x100: el recorte `img[:H//P*P, :W//P*P]` la
   deja en 64x96 y salen 24 parches. Error típico: un PNG leído con `plt.imread` trae 4 canales y el
   `reshape` falla; hay que quedarse con `img[..., :3]`.
3. **Sube la dimensión.** Con `D = 64`, `embeddings` queda (16, 64); el coste de la atención no cambia
   (depende del número de parches), solo crece el tamaño de cada vector.
4. **Baraja a propósito.** La reconstrucción desde `parches_baraj` da un mosaico irreconocible; la
   comprobación de la bolsa imprime True (y la colección ordenada de vectores también es idéntica).
5. **Busca el parche más raro:** con el parecido medio de cada fila, el más raro es el parche 5 (el
   círculo, 0.698), luego el 4 y el 1 (los del arco, ~0.78); los del cuadrado (10 y 14) rondan 0.87.

**Tropiezos habituales.**
- Cambiar `P` y no reejecutar de arriba abajo: `n` y las formas quedan viejos; las etiquetas de zona
  (parches 3, 5 y 10) solo valen con `P = 16`.
- Con imágenes propias, `plt.imread` sobre un PNG devuelve 4 canales (RGBA) y el `reshape` de la sección
  2 falla con un tamaño imposible.
- Confundir el parecido con vectores crudos (media 0.886, manda el brillo) con lo que hará la proyección
  aprendida: aquí no se separa por forma.
- Creer que barajar «rompe» la información: la bolsa es idéntica (True); lo que se pierde sin posición es
  el dónde estaba cada parche.

**Para la clase.**
Ejecutar primero la sección 5 y preguntar antes si trocear pierde información: que el error máximo sea
0.000000 sorprende. Enseñar en directo la sección 7 (barajar) junto a la opcional 8 (posición): es donde
se ve para qué sirve la posición. Pedir la apuesta sobre la matriz de parecido (sección 10) antes de
ejecutarla y discutir por qué el círculo «se parece» al cuadrado: el brillo manda. Si hay poco tiempo,
saltar la sección 8; el cuaderno entero tarda unos segundos en Colab.

### Buscar imágenes por su contenido: el germen de la búsqueda multimodal
`Facsímil 11/03-buscar-imagenes-por-contenido.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-buscar-imagenes-por-contenido.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La colección de 6 imágenes queda como vectores de 24 números (3 canales x 8 bins), todos con norma
  1.00.
- Con la consulta naranja, el ranking trae «atardecer» primero (0.969) y manda al fondo «campo (verde
  claro)» (0.263); el primero queda a 0.25 de la consulta y el último, a 1.21.
- Sin normalizar, la miniatura de color plano (norma 13.9, frente a 7.5-10.0 del resto) se cuela primera
  en el ranking bruto; con coseno vuelve a su sitio, detrás del atardecer.
- La precisión@k con relevantes atardecer y lava da 1.00, 1.00 y 0.67 para k = 1, 2, 3.
- Los dos verdes (liso y rayado) tienen similitud solo color 0.951; sumando textura baja a 0.833.
- La maqueta de texto trae el atardecer a «algo cálido», la nieve a «algo luminoso» y el mar a «algo
  frío»; con la consulta ruidosa el primer resultado no cambia, aunque se remueven 4 de 6 posiciones.

**Ejercicios.**
1. **Busca con otra consulta** Probado con un azul de mar: sale «mar» primero (0.998) y el segundo, ya
   lejos, es «bosque» (0.548). Con un blanco de nieve, «nieve» sale primera (1.000).
2. **Sube los `bins`** Con 32 bins el orden del ranking es idéntico al de 8 bins para esta colección
   (mismo orden: True). Error típico: recalcular los descriptores de la colección y no el de la consulta,
   con lo que los vectores no son comparables.
3. **Cambia el conjunto relevante** Con solo el atardecer como relevante: precisión@1 = 1.00, precisión@2
   = 0.50 (la lava deja de contar) y precisión@3 = 0.33.
4. **Sube el `peso_textura`** La similitud entre la consulta naranja y la lava roja (misma textura) sube
   de 0.689 con peso 0 a 0.958 con peso 25 y 0.988 con peso 50: la textura acaba borrando la diferencia
   de color.
5. **Añade consultas de texto** Con la dirección [0, 0.4, 1] (poco cálido, claro, muy saturado) la
   maqueta responde «atardecer (naranja)», no un verde: el verde de la colección no es especialmente
   saturado. La maqueta solo mira esos tres ejes de color global.

**Tropiezos habituales.**
- Cambiar `bins` y reejecutar solo la celda del descriptor de la colección: los vectores de la consulta
  quedan con otra longitud y el producto escalar falla.
- Olvidar normalizar: la miniatura de color plano gana por tamaño (norma 13.9) y el ranking deja de
  medir parecido.
- Elegir un conjunto relevante demasiado fácil (solo lo naranja para una consulta naranja) hace que
  precisión@1 valga siempre 1.00: la métrica no informa de nada.
- En la maqueta de texto, creer que «verde» es un eje: solo hay calidez, claridad y saturación.

**Para la clase.**
Antes de ejecutar la sección 4, pedir que apuesten qué traerá el buscador para una consulta naranja y
qué imagen aparecerá la última. La sección 6 (normalizar) es la que más carga conceptual tiene: enseñar
en directo el ranking bruto junto al de coseno y dejar que descubran a la miniatura colándose. La
maqueta de texto (sección 10) funciona como cierre: preguntar qué imagen traerá «algo frío» antes de
ejecutar la celda. Si hay poco tiempo, se pueden saltar las secciones 8 y 9 (textura). El cuaderno
completo corre en pocos segundos: conviene ejecutarlo entero antes de la clase.


## Facsímil 12 · Lógica, conocimiento e incertidumbre

### Lógica y resolución: razonar con reglas, no con datos
`Facsímil 12/01-logica-y-resolucion.ipynb`

![Principio del cuaderno y figuras que dibuja](img/01-logica-y-resolucion.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La tabla de verdad de p → q tiene 4 filas y solo es falsa en p=V, q=F; el modus ponens
  ((p → q) ∧ p) → q sale «válida (tautología)» y p ∧ ¬p, «insatisfacible (contradicción)».
- El argumento encadenado p, p → q, q → r ⊢ r llega a la cláusula vacía □ en 3 pasos de resolución; la
  falacia de afirmar el consecuente agota la saturación con 3 cláusulas y sin contradicción.
- DPLL decide el conjunto del argumento con 0 decisiones y 3 propagaciones (todo queda forzado); en el
  barrido aleatorio, con n=18 la tabla de verdad necesitaría 262144 filas y a DPLL le bastan 12
  decisiones.
- La unificación falla en f(X, X) ~ f(a, b) y en X ~ f(X) (occurs-check), y da {X -> a, Y -> f(a)} para
  p(X, f(X)) ~ p(a, Y).
- La consulta abuelo(tom, QUIEN) responde abuelo(tom, ana) y abuelo(tom, pat), con la traza del
  encadenamiento hacia atrás a la vista.

**Ejercicios.**
1. **Tu propio argumento.** Con «estudia → aprueba» y «estudia», negada «aprueba», la refutación llega a
   la cláusula vacía (VÁLIDO). Con la falacia («llueve → mojado» y «mojado», querer concluir «llueve»)
   no llega: NO válido. Error típico: olvidar negar la conclusión antes de pasar todo a cláusulas.
2. **Equivalencias.** La De Morgan del «o» sale True y la distributiva
   a ∨ (b ∧ c) ≡ (a ∨ b) ∧ (a ∨ c) también; un control falso ((p ∨ q) ≡ (p ∧ q)) sale False.
3. **El umbral de la dificultad.** Con la misma semilla, pasar de `3 * n` a `int(4.3 * n)` multiplica
   las propagaciones totales del barrido por más de dos (181 → 429) y deja el máximo de decisiones al
   final del barrido: en n=17 son 13 frente a 11.
4. **Amplía el mini-Prolog.** La consulta antepasado(tom, QUIEN) devuelve los cuatro descendientes
   (bob, ana, pat y eva) y la traza (33 líneas) muestra la regla recursiva reutilizándose sobre sí
   misma hasta agotar el árbol genealógico.

**Tropiezos habituales.**
- Lanzar `refuta` con las premisas sin negar la conclusión: el conjunto es satisfacible (sale SAT) y la
  refutación no puede llegar a □.
- Escribir `range(n * 4.3)` sin el `int`: la razón del ejercicio 3 debe ser un número de cláusulas.
- Reutilizar variables de reglas sin renombrarlas: la X de un uso se mezcla con la de otro y el motor
  del mini-Prolog deduce disparates.
- Confundir implicación con equivalencia: «estoy mojado» no demuestra «llueve»; la regla solo va en un
  sentido.

**Para la clase.**
Ejecutar primero la sección 7 y seguir en la pizarra las tres cláusulas que llevan a □: es el corazón
del cuaderno. Antes de la sección 9, pedir una apuesta: cuántas decisiones le bastarán a DPLL para
n=18, frente a las 262144 filas de la tabla de verdad. El barrido aleatorio (celda 28) tarda pocos
segundos y su gráfico enseña la poda; el experimento del umbral puede dejarse como ampliación. La
consulta del mini-Prolog funciona muy bien proyectando la traza en directo y preguntando por qué cada
regla se renombra.

### Bayes y redes bayesianas: razonar con probabilidades
`Facsímil 12/02-bayes-y-redes-bayesianas.ipynb`

![Principio del cuaderno y figuras que dibuja](img/02-bayes-y-redes-bayesianas.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El calentamiento de la sección 1 da posterior = 0.7273; el test «`99 %` fiable» con prevalencia del
  1 % da P(enfermo | positivo) = 0.1667 (16.7 %), uno de cada 6 positivos.
- El barrido de prevalencias sube de 0.0194 (prevalencia 0.001) a 0.9519 (prevalencia 0.500): con la
  prueba fija, la tasa base manda.
- Naive Bayes a mano da acierto 1.000 en entrenamiento y en prueba; coincide con scikit-learn (True en
  previa, verosimilitudes y predicciones) y la matriz de confusión es 4 y 4 aciertos, sin errores.
- La red de la alarma: la conjunta suma 1.0 y, con Juan y María llamando, P(robo) sube de 0.0010 a
  0.2842 (28.4 %).
- La tabla de evidencias escala la sospecha (sin observar nada 0.0010; solo Juan 0.0163; alarma
  0.3736) y el terremoto la desploma a 0.0033: reduce la sospecha a 1/114 (*explaining away*).

**Ejercicios.**
1. **Test médico menos fiable:** Con especificidad 0.90, P(enfermo | positivo) cae de 0.1667 a 0.0909:
   uno de cada once positivos. Más falsos positivos ensanchan el denominador y empeoran la confianza.
2. **Solo un vecino:** P(robo | Juan llama, María no llama) = 0.0051 (0,5 %): el silencio de María casi
   devuelve la sospecha a la previa (0.001), porque María casi siempre llama cuando hay alarma (0.70).
3. **Tu propio correo:** Una frase con «haz clic», «premio» y «gratis» sale 1 (spam); una con palabras
   del corpus legítimo («informe», «ventas») sale 0. Error típico: escribir sin tildes («aqui»), que
   no está en el vocabulario y se ignora sin avisar.
4. **¿Y si Juan es un exagerado?:** Con `P_juan[0] = 0.50`, P(robo | Juan llama) cae a 0.0017; con
   0.90 se queda en 0.0010, exactamente la previa: si llama igual de a menudo sin alarma, su llamada
   no informa de nada.

**Tropiezos habituales.**
- Confundir P(+ | enfermo) con P(enfermo | +): el error estrella del cuaderno; sin la prevalencia, el
  número no significa nada.
- Cambiar `especificidad`, `P_juan` o `P_maria` y no reejecutar las consultas posteriores: las salidas
  siguen mostrando la red vieja.
- Quitar el suavizado de Laplace (alpha): una palabra sin cuentas en una clase anula todo el producto.
- Escribir las frases de prueba con tildes distintas de las del entrenamiento: esas palabras no están
  en el vocabulario y desaparecen del cómputo sin error.

**Para la clase.**
Antes de ejecutar la sección 2, pedir una apuesta: de cuántos positivos uno está enfermo de verdad. El
16.7 % con un test «99 % fiable» es el momento del cuaderno. La tabla de la sección 7 funciona bien
leyéndose fila a fila y preguntando por qué el terremoto desploma la sospecha de robo (*explaining
away*). El bloque de Naive Bayes (secciones 4 y 5) se puede acelerar mostrando solo la coincidencia
con scikit-learn y la matriz de confusión. El cuaderno corre entero en pocos segundos; conviene dejar
margen para los cuatro ejercicios, que son rápidos.

### Lógica difusa: cuando «verdadero» y «falso» no bastan
`Facsímil 12/03-logica-difusa.ipynb`

![Principio del cuaderno y figuras que dibuja](img/03-logica-difusa.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- Las tres funciones de pertenencia dibujadas juntas (triangular con pico, trapezoidal con meseta,
  gaussiana con campana suave) y, a 26,0 grados, frío 0,000, templado 0,607 y caliente 0,333: los
  grados no suman 1.
- Los operadores de Zadeh con 0,7 y 0,4: Y 0,4 (el mínimo), O 0,7 (el máximo) y NO 0,3.
- Los factores de certeza de MYCIN: 0,6 y 0,4 a favor dan 0,76; 0,6 y −0,3 en conflicto dan 0,43;
  −0,5 y −0,4 en contra dan −0,7; y una regla de 0,8 con antecedente de 0,7 atenúa la conclusión a
  0,56.
- El controlador de Mamdani para servicio 6,5 y comida 9,8: fuzzificación con aceptable 0,700 y
  excelente 0,300, la regla de la propina alta gana con 0,960 y el centroide cae en 14,81 % (figura
  del área agregada con la línea roja del centroide).
- La superficie de control (la malla de servicio y comida) da propinas de 4,33 % a 21,01 % y se ve
  suave, sin escalones.
- Frente al controlador por umbrales sobre la diagonal servicio = comida: entre 6,6 y 6,8 el de
  umbrales salta de 15,0 % a 22,0 % y el difuso sube solo de 13,22 % a 13,37 %.

**Ejercicios.**
1. **Pon servicio y comida muy bajos (1 y 2)** Sale `R1 baja=0.800` (el servicio 1 es «malo» con
   0,800 y la comida 2 «mala» con 0,600), `R2 media=0.200`, `R3 alta=0.000` y una propina de 8,18 %.
   Si se ejecuta sin `verbose=True` solo se ve el número final, sin el reparto de fuerzas.
2. **Pon un servicio mediocre (5) y una comida excelente (10)** Salen `R2 media=1.000` y
   `R3 alta=1.000`: empatan y la propina queda en 14,68 %, casi la misma que la del caso de
   referencia (14,81 %). Contraintuitivo: mejor servicio y comida perfecta no suben la propina
   porque el empate reparte el peso entre las dos zonas.
3. **Modifica los rangos de los conjuntos** Con «aceptable» más estrecho (`trimf(x, 0, 4, 8)` en
   `serv_acep`) el caso de referencia (6.5, 9.8) sube de 14,81 % a 15,59 %; los extremos de la malla
   no se mueven (4,33 % y 21,01 %). Tropiezo típico: editar la definición y no volver a ejecutar
   las celdas de abajo, con lo que ni la propina ni la superficie cambian.

**Tropiezos habituales.**
- Confundir grado de pertenencia con probabilidad: 0,607 de «templado» no es «un 60,7 % de
  probabilidades de que sea templado»; por eso los grados no suman 1.
- Etiquetas sin solapar: si los conjuntos no se pisan, la salida vuelve a dar saltos bruscos y el
  controlador difuso se queda en un `if/else` disfrazado.
- Mezclar certeza total a favor y en contra: `cf_combina(1.0, -1.0)` lanza un `ValueError` (la
  fórmula divide por cero); no es un fallo del cuaderno, es que no hay respuesta posible.
- Cambiar `mi_servicio` o un conjunto y no reejecutar las celdas posteriores: figuras y números se
  quedan con los valores antiguos.

**Para la clase.**
Antes de ejecutar el controlador conviene preguntar qué propina daría un «if/else» para un servicio
de 6,5 y una comida de 9,8, y anotarla en la pizarra. En directo funcionan bien dos celdas: el área
agregada con su centroide (se ve de dónde sale el 14,81 %) y la comparación con umbrales (el salto
frente a la curva suave). La superficie de control es el momento fotográfico: merece una pausa para
mirarla sin escalones. Si hay poco tiempo, los factores de certeza de MYCIN pueden saltarse sin
romper el hilo. El cuaderno entero lleva unos 15 minutos con explicaciones.

### Sistemas expertos: encadenamiento hacia delante y hacia atrás
`Facsímil 12/04-encadenamiento-sistemas-expertos.ipynb`

![Principio del cuaderno y figuras que dibuja](img/04-encadenamiento-sistemas-expertos.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El encadenamiento hacia delante con Lucía dispara `R1`–`R5` en una sola pasada, concluye
  aprobar_prestamo (True) y cuenta 16 comprobaciones de regla hasta el punto fijo.
- La resolución de conflictos sobre el tipo de interés da tres ganadoras: orden → `Ra`
  (tipo_estandar), especificidad → `Rb` (tipo_estandar), recencia → `Rc` (tipo_preferente).
- El encadenamiento hacia atrás demuestra aprobar_prestamo (True) con 5 comprobaciones, y la tabla
  comparativa muestra 16 frente a 5 (con la nota de que cada motor cuenta en una unidad distinta).
- La propagación de factores de certeza termina en CF final de 'aprobar_prestamo' = 0.5320
  (~53% de certeza), arrastrada por el eslabón más débil (`capacidad_pago`, 0.5600).
- El módulo de explicación reconstruye el «por qué» como cadena de reglas: `R5` arriba, `R4` y `R3`
  debajo, hasta los datos del formulario.
- El caso de Mario dispara `R6` y `R7` y concluye denegar (¿Denegar? True, ¿Aprobar? False); la
  figura final compara las barras de 16 y 5 comprobaciones.

**Ejercicios.**
1. **Quita el ahorro a Lucía.** No se aprueba: sin `ahorro_suficiente` no dispara `R3`, falta
   `capacidad_pago` y `R5` se queda quieta; disparan `R1`, `R2` y `R4`, y no se aprueba ni se
   deniega (¿Aprobar? False, ¿Denegar? False). Error típico: hacer `HECHOS_LUCIA.remove(...)` sobre
   el conjunto original en vez de copiarlo: las celdas siguientes (CF, explicación) quedan con los
   hechos cambiados.
2. **Sube el perfil de Mario.** Disparan `R1`, `R6` y `R7`: `R7` y `R8` compiten por
   `denegar_prestamo`, gana `R7` por ir delante en la base y `R8` no se dispara porque su
   consecuente ya está en los hechos (¿Denegar? True). Muchos esperan que disparen las dos: con este
   motor, una regla cuyo consecuente ya se conoce no aporta nada y no se dispara.
3. **Duda de la regla decisiva.** La certeza final cae de 0.5320 (~53 %) a 0.2800 (~28 %): `R5`
   multiplica su cf nuevo (0.5) por su eslabón más débil, `capacidad_pago` (0.56). Error típico:
   bajar el 0.5 en el diccionario `CF_HECHOS` en vez de en la regla de `BASE_REGLAS`, y no ver
   ningún cambio.

**Tropiezos habituales.**
- Confundir motor y conocimiento: cuando el sistema decide mal, lo que hay que corregir casi siempre
  son las reglas, no el bucle de inferencia.
- Dejar la resolución de conflictos implícita: el ejercicio 2 muestra que la misma base produce
  decisiones distintas según la estrategia.
- Bucles: sin la condición de punto fijo el hacia delante no termina; con reglas circulares (A
  necesita B y B necesita A) el hacia atrás se enreda en recursión infinita.
- Tomar el CF por una probabilidad: no suman 1 ni cumplen las leyes de Bayes; y la comparación 16
  frente a 5 no es un ahorro literal (cada motor cuenta en una unidad distinta).

**Para la clase.**
La celda clave es la traza del encadenamiento hacia delante: conviene leerla regla a regla en voz
alta antes de pasar a la resolución de conflictos. Pregunta útil antes de ejecutarla: «con las tres
reglas listas, ¿cuál debería ganar y por qué?». La comparación de costes (16 frente a 5) merece una
pausa para leer la nota de las unidades distintas. Si hay poco tiempo, la sección de factores de
certeza puede saltarse sin romper el hilo (enlaza con el capítulo 3). La ejecución entera lleva
menos de un minuto: el tiempo de clase se va en leer las trazas, no en esperar.

### Razonamiento causal: correlación no es causa
`Facsímil 12/05-razonamiento-causal.ipynb`

![Principio del cuaderno y figuras que dibuja](img/05-razonamiento-causal.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- La correlación helados–ahogamientos sale 0.722 (figura de la nube coloreada por temperatura) y la
  correlación parcial dado temp cae a −0.031: al controlar el confusor, la relación se desploma.
- La paradoja de Simpson con los datos reales del estudio de Charig: A gana en cálculos pequeños
  (93.1 % frente a 86.7 %) y en grandes (73.0 % frente a 68.8 %), pero pierde en el total (78.0 %
  frente a 82.6 %).
- El efecto ingenuo (observado) sale +0.440 y el efecto causal (intervenido) +0.200; la figura de
  tres barras lo resume con la línea del efecto real.
- La fórmula de ajuste reproduce el `do` exactamente (0.600 frente a 0.600 y 0.400 frente a 0.400) y
  la celda imprime Coinciden: True.
- El colisionador: la correlación talento–suerte es −0.009 en todos los proyectos y −0.586 solo
  entre los financiados (figura de dos paneles, en rojo los financiados).

**Ejercicios.**
1. **Confusor más fuerte:** el efecto ingenuo sube a +0.560 (el sesgo se infla, porque Z decide casi
   del todo quién recibe X) y el `do` y el ajustado se quedan en +0.200: romper `Z -> X` aísla el
   efecto de lo que decida Z.
2. **Sin confusor:** el efecto ingenuo cae a +0.200 y sale idéntico al `do` y al ajustado
   (`Coinciden: True`): sin puerta trasera, observar e intervenir son el mismo número.
3. **Simpson al revés:** con las cifras de A y B intercambiadas en `datos`, B acapara los casos
   graves, gana en cada subgrupo (93.1 % y 73.0 %) y pierde el total (78.0 % frente a 82.6 %): gana
   A, el que antes perdía. La inversión no depende de quién acapare los graves.
4. **Colisionador más selectivo:** la correlación inventada se hace más fuerte: de −0.586 (el 20 %
   financiado) a −0.734 (el 5 %); cuanto más selectivo el filtro, más marcado el acoplamiento.

**Tropiezos habituales.**
- Leer $P(Y\mid X)$ como si fuera $P(Y\mid \text{do}(X))$: el error más caro del cuaderno (+0.440 no
  es el efecto de X; +0.200 sí).
- Ajustar por todo «por si acaso»: si una de las variables ajustadas es un colisionador, el ajuste
  crea sesgo en vez de quitarlo.
- Cambiar `P_X1_dado_Z` o `datos` y no volver a ejecutar las celdas de cálculo posteriores: los
  números se quedan con el modelo antiguo.
- Creer que la coincidencia ajuste = `do` es un hallazgo empírico: aquí es de construcción (misma
  suma, línea a línea); el hallazgo real sería recuperarlo de conteos observados.

**Para la clase.**
La celda que hay que enseñar en directo es la del operador do: preguntar antes de ejecutar si romper
la flecha `Z -> X` subirá o bajará el +0,44 observado, y luego mostrar el +0,200. La paradoja de
Simpson funciona bien en pizarra con los cuatro números del estudio de Charig antes de ejecutar la
celda de barras. El colisionador es el concepto más contraintuitivo: preguntar primero por qué,
entre
los financiados, sobra talento cuando falta suerte. Si hay poco tiempo, la correlación parcial de la
sección 1 se puede explicar rápido y saltar a la sección 3. La ejecución entera lleva alrededor de
un minuto; la sesión completa, unos 25 minutos con calma.

### Razonamiento no monótono: retractarse cuando llega un dato nuevo
`Facsímil 12/06-razonamiento-no-monotono.ipynb`

![Principio del cuaderno y figuras que dibuja](img/06-razonamiento-no-monotono.webp)

**Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
- El razonador clásico concluye `['ave', 'vuela']` desde `{ave}` y, al añadir pingüino, mantiene
  «vuela» y afirma «vuela» y «no_vuela» a la vez: monotonía True y contradicción.
- El razonador por defecto retracta: con solo «ave» concluye «vuela» (True) y al conocer «pingüino»
  la extensión es `['ave', 'no_vuela', 'pingüino']` y «vuela» desaparece (False).
- La negación por fallo responde ¿vuela piolín? True y ¿vuela pingu? False, y la misma consulta
  sobre pingu pasa de True a False al añadir el hecho «es pingüino».
- En Reiter, con «ave» la extensión es `['ave', 'vuela']` y con «pingüino» `['ave', 'no_vuela',
  'pingüino']`; en el rombo de Nixon salen 2 extensiones, una con «pacifista» y otra con
  «no_pacifista».
- En AGM, expandir con «¬mojado» rompe la consistencia (la base pasa a implicar «llueve» y «¬llueve»
  a la vez); tras revisar quedan `['(llueve→mojado)', '¬mojado']`, consistentes, con «llueve»
  retractado (True) y un único modelo, el de lluvia falsa y calle seca.
- En Dung, la extensión fundamentada del juicio es `['A', 'C']` (reinstalación de A) y coincide con
  la preferida; en el conflicto simétrico x–y hay dos preferidas y la fundamentada sale vacía. La
  figura del grafo pinta A y C en verde y B en rojo.

**Ejercicios.**
1. **Otra excepción.** La extensión sale `['ave', 'nada', 'no_vuela', 'pingüino']`: «nada» y
   «no vuela» conviven porque la regla de volar sigue bloqueada y la de nadar es consistente.
   Tropiezo típico: encadenar desde `{'ave'}` en vez de `{'pingüino'}` y no ver «nada», porque el
   prerrequisito del default nuevo nunca llega a cumplirse.
2. **Un tercer default en Nixon.** Siguen saliendo 2 extensiones y el default nuevo se cuela en las
   dos: `['academico', 'cuaquero', 'esceptico', 'no_pacifista', 'republicano']` y su gemela con
   «pacifista». Los que chocan siguen dividiendo; el que no choca con nadie entra siempre.
3. **Cambia el atrincheramiento.** La traza se invierte: se conserva «llueve» (rango 3) y se
   descarta la ley (rango 1); tras revisar la base es `['llueve', '¬mojado']`, consistente, y ya no
   se concluye «¬llueve»: la calle seca deja de refutar la lluvia.
4. **Rompe la reinstalación.** No: la fundamentada pasa de `['A', 'C']` a `['B', 'D']`. D tumba a C,
   B revive al quedarse sin atacante y A pierde a su único defensor.
5. **Un ciclo de tres.** La fundamentada sale vacía y la única preferida es el conjunto vacío: en el
   ciclo x→y→z→x cada argumento tiene un atacante sin respuesta, así que nadie se defiende.

**Tropiezos habituales.**
- Confundir «no probado» con «falso»: la negación por fallo descansa en la suposición de mundo
  cerrado; con una base incompleta concluye falsedades con total aplomo.
- Quedarse con una sola extensión de Nixon y presentarla como «la» conclusión: el sistema no elige,
  muestra los dos mundos.
- Tratar la revisión como una expansión: sin contraer, la base inconsistente implica cualquier cosa.
- Ejecutar por tramos: si se salta la celda que define `K` o `VARS`, las celdas de AGM fallan con
  variables que no existen.
- Leer las flechas de Dung como implicaciones: la aceptación de un argumento se calcula, no se ve a
  simple vista.

**Para la clase.**
Es el cuaderno más denso del facsímil: conviene anunciar que son cuatro teorías seguidas y que la
sección 5 (Dung) es opcional. La pregunta que funciona antes de ejecutar Nixon es «¿cuántas
extensiones saldrán: una, dos o cuatro?», y después conviene discutir cuál elegirían y por qué. En
AGM funciona preguntar en pizarra, antes de la variación del ejercicio 3, qué se sacrificaría si
«llueve» fuera la creencia más firme. Si hay poco tiempo, saltarse la sección 5 ahorra unos diez
minutos sin romper el hilo; el resto lleva unos 30 minutos con calma.
