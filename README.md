# Cuadernos de «Inteligencia artificial para gente curiosa»

Cuadernos interactivos (Jupyter / Google Colab) que acompañan al facsímil
**Inteligencia artificial para gente curiosa**. Cada uno explica un concepto
**paso a paso**, se ejecuta de principio a fin con **salidas reales** y referencia
el capítulo del facsímil que ilustra.

- **Web del facsímil:** https://iaparagentecuriosa.com/
- **Autor:** @686f6c61
- **Versión:** 1.0
- **Licencia:** material pedagógico de uso educativo.

Pulsa **«abrir en Colab»** en cualquier cuaderno para ejecutarlo gratis en el
navegador, o **«descargar»** para correrlo en tu ordenador. Cada cuaderno declara
sus dependencias en la primera celda; en Colab no necesitas instalar nada, y para
tu ordenador `requirements.txt` (junto a este README) las reúne todas:
`pip install -r requirements.txt`. Las carpetas **Facsímil NN** se corresponden
con los facsículos del libro.

## Índice (27 cuadernos)

### Facsímil 01 · Los cimientos

- **Una red neuronal a mano, con NumPy** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb)) — 30 celdas
- **Entrenamiento vs inferencia: el sobreajuste, en directo** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb)) — 21 celdas
- **Machine learning clásico que decide de verdad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb)) — 23 celdas

### Facsímil 02 · Inteligencia clásica

- **Buscar en un mapa: BFS, DFS, coste uniforme y A\*** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb)) — 17 celdas
- **Sudoku como CSP: fuerza bruta frente a propagación** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb)) — 18 celdas
- **Planificar de verdad: el mundo de bloques** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb)) — 17 celdas
- **Decidir contra alguien: minimax y poda alfa-beta** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb)) — 18 celdas

### Facsímil 03 · Arquitecturas y modelos

- **Atención a mano: Q, K, V y la máscara causal** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb)) — 20 celdas
- **Cómo elige palabras un LLM: temperatura, top-k y top-p** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb)) — 17 celdas
- **Cuantización: cómo cabe un modelo gigante en tu portátil** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb)) — 19 celdas
- **Un mini-GPT desde cero: constrúyelo y míralo pensar** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb)) — 32 celdas

### Facsímil 04 · La caja de herramientas

- **Tokens, contexto y coste: la factura de un LLM** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb)) — 18 celdas
- **Salidas estructuradas: que el modelo rellene tu formulario** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb)) — 17 celdas

### Facsímil 05 · Agentes y orquestación

- **Un agente ReAct mínimo, paso a paso** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb)) — 16 celdas
- **Function calling: el contrato entre el modelo y tus herramientas** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb)) — 14 celdas

### Facsímil 06 · Construir y operar

- **Observabilidad: la caja negra que sí puedes mirar** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb)) — 15 celdas
- **Routing, fallback y presupuesto: el modelo adecuado para cada tarea** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb)) — 16 celdas

### Facsímil 07 · Evaluar, calibrar e interpretar

- **El coste del error: dónde poner el umbral** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb)) — 15 celdas
- **Calibración: cuando el modelo dice «90%», ¿es un 90%?** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb)) — 15 celdas

### Facsímil 08 · La ciencia de los datos

- **Leakage: cómo te engañas sin querer (y crees que tu modelo es genial)** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb)) — 16 celdas
- **Slices y sesgo: el promedio miente** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb)) — 16 celdas

### Facsímil 09 · Seguridad, privacidad y gobernanza

- **Minimizar y anonimizar: tratar datos personales con cabeza** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb)) — 16 celdas
- **Inyección de prompt: cuando el dato te da órdenes** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb)) — 15 celdas

### Facsímil 10 · Aprendizaje por refuerzo

- **Aprender a decidir: MDP, Bellman y un mundo de casillas** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb)) — 16 celdas
- **Explorar o explotar: el dilema de los bandidos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb)) — 13 celdas

### Facsímil 11 · IA multimodal y percepción

- **De píxeles a patches: cómo una imagen entra en un Transformer** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb)) — 16 celdas
- **Buscar imágenes por su contenido: el germen de la búsqueda multimodal** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb)) — 15 celdas
