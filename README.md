# Cuadernos de «Inteligencia artificial para gente curiosa»

[![Comprobar cuadernos](https://github.com/686f6c61/iaparagentecuriosa-notebooks/actions/workflows/cuadernos.yml/badge.svg)](https://github.com/686f6c61/iaparagentecuriosa-notebooks/actions/workflows/cuadernos.yml)

Cuadernos interactivos (Jupyter y Google Colab) que acompañan al facsímil **Inteligencia artificial para gente
curiosa**. Cada uno explica un concepto **paso a paso**, se ejecuta de principio a fin y remite al capítulo del
facsímil que ilustra.

- **Web:** https://iaparagentecuriosa.com/
- **Autor:** @686f6c61
- **Versión de esta edición:** 1.1 (12 de diciembre de 2026). Lo que cambia respecto a la 1.0 está en
  [CHANGELOG.md](CHANGELOG.md).
- **Licencia:** MIT para los cuadernos y los scripts (ver `LICENSE`). El texto del libro y el material editorial
  llevan CC BY 4.0, como se indica en la web.

## Cómo abrir un cuaderno

**En Colab, sin instalar nada.** Pulsa la insignia «Abrir en Colab» que lleva cada cuaderno al principio, o el
enlace «abrir en Colab» del índice. Colab los ejecuta en la nube, gratis y en el navegador; necesitas una cuenta
de Google.

**En tu ordenador.** Descarga el cuaderno o clona el repositorio, instala lo que necesite y ábrelo con Jupyter:

```
pip install -r requirements.txt
pip install notebook
jupyter notebook "Facsímil 07/02-coste-error-umbral.ipynb"
```

`requirements.txt` reúne las dependencias de la edición 1.1 (F01–F12); F13–F16 llevan su propia preparación fijada. Si solo vas a ejecutar alguno, instala solo
los paquetes que declara su primera celda de código.

**En los dos casos**, ejecuta las celdas de arriba abajo y en orden (en Colab: *Entorno de ejecución → Ejecutar
todas*). Los cuadernos se guardan **sin resultados**: los números y las figuras aparecen al ejecutar, y son los
que salen del código de verdad. Si cambias un dato, cambian; esa es la idea. Si es tu primera vez con un
cuaderno, empieza por [Antes de empezar](00-antes-de-empezar.ipynb): cinco minutos sobre el orden de ejecución
y sobre qué hacer cuando algo falla.

## Índice

<!-- índice: generado por scripts/generar_readme.py; no editar a mano -->

Duración aproximada, número de celdas (de texto y de código) y paquetes de cada cuaderno. En Colab viene todo preinstalado; en tu ordenador, `pip install -r requirements.txt`. Debajo de cada lista van esos mismos cuadernos y las figuras que dibujan, en el mismo orden: pulsa una imagen para verla entera.

### Antes de empezar

- **Antes de empezar: cómo usar estos cuadernos** — 5 minutos · 22 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/00-antes-de-empezar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/00-antes-de-empezar.ipynb))

<a href="docs/img/00-antes-de-empezar.webp"><img src="docs/img/min/00-antes-de-empezar.webp" width="32%" align="top" alt="Antes de empezar: cómo usar estos cuadernos (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 01 · Los cimientos

- **Una red neuronal a mano, con NumPy** — cap. 4 a 7 · 20 minutos · 40 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb))
- **Entrenamiento vs inferencia: el sobreajuste, en directo** — cap. 10 · 18 minutos · 26 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb))
- **Machine learning clásico que decide de verdad** — caps. 11 y 2 · 18 minutos · 34 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb))

<a href="docs/img/02-red-neuronal-a-mano.webp"><img src="docs/img/min/02-red-neuronal-a-mano.webp" width="32%" align="top" alt="Una red neuronal a mano, con NumPy (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-sobreajuste-en-directo.webp"><img src="docs/img/min/03-sobreajuste-en-directo.webp" width="32%" align="top" alt="Entrenamiento vs inferencia: el sobreajuste, en directo (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-ml-clasico-que-decide.webp"><img src="docs/img/min/04-ml-clasico-que-decide.webp" width="32%" align="top" alt="Machine learning clásico que decide de verdad (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 02 · Inteligencia clásica

- **Buscar en un mapa: BFS, DFS, coste uniforme y A\*** — cap. 1 a 3 · 18 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb))
- **Sudoku como CSP: fuerza bruta frente a propagación** — cap. 5 a 7 · 15 minutos · 41 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb))
- **Planificar de verdad: el mundo de bloques** — cap. 9 y 10 · 15 minutos · 36 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb))
- **Decidir contra alguien: minimax y poda alfa-beta** — cap. 11 · 15 minutos · 34 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb))

<a href="docs/img/01-busqueda-bfs-dfs-ucs-astar.webp"><img src="docs/img/min/01-busqueda-bfs-dfs-ucs-astar.webp" width="32%" align="top" alt="Buscar en un mapa: BFS, DFS, coste uniforme y A* (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-sudoku-como-csp.webp"><img src="docs/img/min/02-sudoku-como-csp.webp" width="32%" align="top" alt="Sudoku como CSP: fuerza bruta frente a propagación (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-planificacion-mundo-bloques.webp"><img src="docs/img/min/03-planificacion-mundo-bloques.webp" width="32%" align="top" alt="Planificar de verdad: el mundo de bloques (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-minimax-alfa-beta.webp"><img src="docs/img/min/04-minimax-alfa-beta.webp" width="32%" align="top" alt="Decidir contra alguien: minimax y poda alfa-beta (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 03 · Arquitecturas y modelos

- **Atención a mano: Q, K, V y la máscara causal** — cap. 2 y 3 · 18 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb))
- **Cómo elige palabras un LLM: temperatura, top-k y top-p** — cap. 4 · 18 minutos · 35 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb))
- **Cuantización: cómo cabe un modelo gigante en tu portátil** — cap. 6 y 7 · 16 minutos · 33 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb))
- **Un mini-GPT desde cero: constrúyelo y míralo pensar** — cap. 1 a 4 · 10 a 15 minutos · 35 celdas · `matplotlib`, `torch` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb))

<a href="docs/img/01-atencion-a-mano.webp"><img src="docs/img/min/01-atencion-a-mano.webp" width="32%" align="top" alt="Atención a mano: Q, K, V y la máscara causal (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-sampling-temperatura-topk-topp.webp"><img src="docs/img/min/02-sampling-temperatura-topk-topp.webp" width="32%" align="top" alt="Cómo elige palabras un LLM: temperatura, top-k y top-p (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-cuantizacion-que-se-pierde.webp"><img src="docs/img/min/03-cuantizacion-que-se-pierde.webp" width="32%" align="top" alt="Cuantización: cómo cabe un modelo gigante en tu portátil (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-mini-gpt-desde-cero.webp"><img src="docs/img/min/04-mini-gpt-desde-cero.webp" width="32%" align="top" alt="Un mini-GPT desde cero: constrúyelo y míralo pensar (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 04 · La caja de herramientas

- **Tokens, contexto y coste: la factura de un LLM** — cap. 3 · 18 minutos · 34 celdas · `matplotlib`, `numpy`, `tiktoken` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb))
- **Salidas estructuradas: que el modelo rellene tu formulario** — cap. 2 · 18 minutos · 33 celdas · `pydantic` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb))

<a href="docs/img/01-tokens-contexto-coste.webp"><img src="docs/img/min/01-tokens-contexto-coste.webp" width="32%" align="top" alt="Tokens, contexto y coste: la factura de un LLM (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-salidas-estructuradas.webp"><img src="docs/img/min/05-salidas-estructuradas.webp" width="32%" align="top" alt="Salidas estructuradas: que el modelo rellene tu formulario (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 05 · Agentes y orquestación

- **Un agente ReAct mínimo, paso a paso** — cap. 2, 3 y 5 · 16 minutos · 33 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb))
- **Function calling: el contrato entre el modelo y tus herramientas** — cap. 3 · 16 minutos · 34 celdas · `pydantic` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb))
- **El bucle con verificador: optimizar código probando, midiendo y quedándote con lo mejor** — cap. 11 · 15 minutos · 38 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/11-bucle-verificador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/11-bucle-verificador.ipynb))

<a href="docs/img/01-agente-react-minimo.webp"><img src="docs/img/min/01-agente-react-minimo.webp" width="32%" align="top" alt="Un agente ReAct mínimo, paso a paso (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-function-calling-contratos.webp"><img src="docs/img/min/03-function-calling-contratos.webp" width="32%" align="top" alt="Function calling: el contrato entre el modelo y tus herramientas (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/11-bucle-verificador.webp"><img src="docs/img/min/11-bucle-verificador.webp" width="32%" align="top" alt="El bucle con verificador: optimizar código probando, midiendo y quedándote con lo mejor (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 06 · Construir y operar

- **Observabilidad: la caja negra que sí puedes mirar** — cap. 4 · 18 minutos · 34 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb))
- **Routing, fallback y presupuesto: el modelo adecuado para cada tarea** — cap. 5 · 18 minutos · 29 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb))

<a href="docs/img/01-observabilidad-servicio.webp"><img src="docs/img/min/01-observabilidad-servicio.webp" width="32%" align="top" alt="Observabilidad: la caja negra que sí puedes mirar (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-routing-fallback-presupuesto.webp"><img src="docs/img/min/02-routing-fallback-presupuesto.webp" width="32%" align="top" alt="Routing, fallback y presupuesto: el modelo adecuado para cada tarea (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 07 · Evaluar, calibrar e interpretar

- **El coste del error: dónde poner el umbral** — cap. 2 · 18 minutos · 33 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb))
- **Calibración: cuando el modelo dice «90%», ¿es un 90%?** — cap. 5 · 18 minutos · 32 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb))

<a href="docs/img/02-coste-error-umbral.webp"><img src="docs/img/min/02-coste-error-umbral.webp" width="32%" align="top" alt="El coste del error: dónde poner el umbral (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-calibracion-probabilidades.webp"><img src="docs/img/min/05-calibracion-probabilidades.webp" width="32%" align="top" alt="Calibración: cuando el modelo dice «90%», ¿es un 90%? (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 08 · La ciencia de los datos

- **Leakage: cómo te engañas sin querer (y crees que tu modelo es genial)** — cap. 2 y 3 · 20 minutos · 31 celdas · `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb))
- **Slices y sesgo: el promedio miente** — cap. 5 · 18 minutos · 26 celdas · `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb))

<a href="docs/img/02-leakage-como-te-enganas.webp"><img src="docs/img/min/02-leakage-como-te-enganas.webp" width="32%" align="top" alt="Leakage: cómo te engañas sin querer (y crees que tu modelo es genial) (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-slices-sesgo-el-promedio-miente.webp"><img src="docs/img/min/05-slices-sesgo-el-promedio-miente.webp" width="32%" align="top" alt="Slices y sesgo: el promedio miente (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 09 · Seguridad, privacidad y gobernanza

- **Minimizar y anonimizar: tratar datos personales con cabeza** — cap. 2 · 18 minutos · 30 celdas · `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb))
- **Inyección de prompt: cuando el dato te da órdenes** — cap. 3 · 18 minutos · 31 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb))

<a href="docs/img/02-minimizar-anonimizar-pii.webp"><img src="docs/img/min/02-minimizar-anonimizar-pii.webp" width="32%" align="top" alt="Minimizar y anonimizar: tratar datos personales con cabeza (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-inyeccion-de-prompt.webp"><img src="docs/img/min/03-inyeccion-de-prompt.webp" width="32%" align="top" alt="Inyección de prompt: cuando el dato te da órdenes (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 10 · Aprendizaje por refuerzo

- **Aprender a decidir: MDP, Bellman y un mundo de casillas** — cap. 1 · 18 minutos · 31 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb))
- **Explorar o explotar: el dilema de los bandidos** — cap. 3 · 18 minutos · 30 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb))

<a href="docs/img/01-mdp-gridworld-bellman.webp"><img src="docs/img/min/01-mdp-gridworld-bellman.webp" width="32%" align="top" alt="Aprender a decidir: MDP, Bellman y un mundo de casillas (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-bandits-explorar-explotar.webp"><img src="docs/img/min/03-bandits-explorar-explotar.webp" width="32%" align="top" alt="Explorar o explotar: el dilema de los bandidos (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 11 · IA multimodal y sistemas que perciben

- **De píxeles a patches: cómo una imagen entra en un Transformer** — cap. 2 · 18 minutos · 32 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb))
- **Buscar imágenes por su contenido: el germen de la búsqueda multimodal** — cap. 3 y 4 · 18 minutos · 30 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb))

<a href="docs/img/02-de-pixeles-a-patches.webp"><img src="docs/img/min/02-de-pixeles-a-patches.webp" width="32%" align="top" alt="De píxeles a patches: cómo una imagen entra en un Transformer (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-buscar-imagenes-por-contenido.webp"><img src="docs/img/min/03-buscar-imagenes-por-contenido.webp" width="32%" align="top" alt="Buscar imágenes por su contenido: el germen de la búsqueda multimodal (cómo se ve al abrirlo y las figuras que dibuja)"></a>

### Facsímil 12 · Lógica, conocimiento e incertidumbre

- **Lógica y resolución: razonar con reglas, no con datos** — cap. 1 · 25 minutos · 42 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/01-logica-y-resolucion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/01-logica-y-resolucion.ipynb))
- **Bayes y redes bayesianas: razonar con probabilidades** — cap. 2 · 20 minutos · 38 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/02-bayes-y-redes-bayesianas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/02-bayes-y-redes-bayesianas.ipynb))
- **Lógica difusa: cuando «verdadero» y «falso» no bastan** — cap. 3 · 15 minutos · 34 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/03-logica-difusa.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/03-logica-difusa.ipynb))
- **Sistemas expertos: encadenamiento hacia delante y hacia atrás** — cap. 4 · 15 minutos · 34 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/04-encadenamiento-sistemas-expertos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/04-encadenamiento-sistemas-expertos.ipynb))
- **Razonamiento causal: correlación no es causa** — cap. 5 · 25 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/05-razonamiento-causal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/05-razonamiento-causal.ipynb))
- **Razonamiento no monótono: retractarse cuando llega un dato nuevo** — cap. 6 · 30 minutos · 35 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/06-razonamiento-no-monotono.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/06-razonamiento-no-monotono.ipynb))

<a href="docs/img/01-logica-y-resolucion.webp"><img src="docs/img/min/01-logica-y-resolucion.webp" width="32%" align="top" alt="Lógica y resolución: razonar con reglas, no con datos (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-bayes-y-redes-bayesianas.webp"><img src="docs/img/min/02-bayes-y-redes-bayesianas.webp" width="32%" align="top" alt="Bayes y redes bayesianas: razonar con probabilidades (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-logica-difusa.webp"><img src="docs/img/min/03-logica-difusa.webp" width="32%" align="top" alt="Lógica difusa: cuando «verdadero» y «falso» no bastan (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-encadenamiento-sistemas-expertos.webp"><img src="docs/img/min/04-encadenamiento-sistemas-expertos.webp" width="32%" align="top" alt="Sistemas expertos: encadenamiento hacia delante y hacia atrás (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-razonamiento-causal.webp"><img src="docs/img/min/05-razonamiento-causal.webp" width="32%" align="top" alt="Razonamiento causal: correlación no es causa (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/06-razonamiento-no-monotono.webp"><img src="docs/img/min/06-razonamiento-no-monotono.webp" width="32%" align="top" alt="Razonamiento no monótono: retractarse cuando llega un dato nuevo (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<!-- /índice -->

### Facsímil 13 · Entrenamiento y adaptación de modelos

Cada cuaderno lleva incluido el ZIP exacto y verifica su SHA-256 antes de ejecutar. CPU, sin cuentas de proveedores ni API de pago. C03–C08 fijan las versiones del laboratorio; los resultados de coma flotante pueden variar entre plataformas.

- **Antes de entrenar: datos, contrato y referencias** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/01-contrato-experimento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/01-contrato-experimento.ipynb)) — 14 celdas
- **Del texto a los lotes: tokenizador y contrato de entrenamiento** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb)) — 12 celdas
- **Entrenar un micro-Transformer: del lote a la curva de aprendizaje** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/03-micro-transformer.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/03-micro-transformer.ipynb)) — 16 celdas
- **Checkpoints y una ejecución que se puede reanudar** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb)) — 14 celdas
- **Adaptar un modelo: ajuste supervisado y LoRA** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/05-sft-lora.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/05-sft-lora.ipynb)) — 16 celdas
- **Memoria, precisión y entrenamiento distribuido** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb)) — 16 celdas
- **Sobreajuste, olvido y regresiones** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb)) — 16 celdas
- **Lo que deberías saber: entrenamiento, adaptación y laboratorio integrador** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb)) — 16 celdas

La serie F13 utiliza kits autocontenidos con huellas verificables. La comprobación de los 35 cuadernos de la edición 1.1 conserva su plantilla original; la comprobación específica de los ocho nuevos se realiza con `python scripts/comprobar_f13.py --ejecutar`.


### Facsímil 14 · Series temporales y predicción

- **Anatomía de una serie temporal** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/01-anatomia-serie.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/01-anatomia-serie.ipynb)) — 18 celdas
- **Calidad del dato, frecuencia, calendarios y valores ausentes** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb)) — 18 celdas
- **Tendencia, estacionalidad y descomposición** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb)) — 18 celdas
- **Ventanas, variables exógenas y fuga de información** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb)) — 18 celdas
- **Modelos clásicos: naïve, ETS, ARIMA y SARIMA** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb)) — 18 celdas
- **Machine learning: regresión y árboles de decisión** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/06-machine-learning.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/06-machine-learning.ipynb)) — 18 celdas
- **Redes neuronales: LSTM, TCN y Transformers** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/07-redes-neuronales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/07-redes-neuronales.ipynb)) — 18 celdas
- **Modelos fundacionales: Chronos y comparación zero-shot** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb)) — 19 celdas
- **Predicción multivariante y jerárquica** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb)) — 18 celdas
- **Detección de anomalías y cambios de régimen** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb)) — 18 celdas
- **Backtesting, intervalos de predicción, calibración y monitorización** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb)) — 19 celdas
- **Laboratorio integrador: predicción eléctrica real a 24 horas** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb)) — 19 celdas

Los doce laboratorios siguen el mismo contrato temporal sobre la demanda horaria de MISO e ISNE, EE. UU. (EIA-930). Los primeros once no incluyen la reserva de diciembre; el último verifica la congelación antes de volver a puntuar la evidencia. No necesitan GPU ni clave. La inferencia Chronos se puede volver a realizar con el checkpoint público fijado; los resultados archivados se verifican sin descargar pesos.


### Facsímil 15 · IA generativa más allá del texto: imagen, vídeo y audio

Diecinueve cuadernos autónomos con el mismo ZIP verificable del libro. CPU, sin cuentas de proveedores ni APIs. Los micromodelos se entrenaron realmente y el integrador conserva una decisión negativa; imágenes, efectos de sonido y geometría son sintéticos propios.

- **Qué significa generar: distribuciones, muestreo y familias de modelos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb)) — 18 celdas
- **Datos y contrato experimental de un generador** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/02-datos-contrato.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/02-datos-contrato.ipynb)) — 18 celdas
- **Espacios latentes: autoencoders, VAE y tokens visuales** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/03-espacios-latentes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/03-espacios-latentes.ipynb)) — 18 celdas
- **GAN, modelos autorregresivos y generación mediante tokens** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb)) — 18 celdas
- **Difusión hacia delante: ruido, varianza y SNR** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/05-difusion-forward.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/05-difusion-forward.ipynb)) — 18 celdas
- **Aprender a eliminar ruido: entrenar un microdenoiser** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/06-denoiser-unet.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/06-denoiser-unet.ipynb)) — 18 celdas
- **Del ruido a la imagen: DDPM, DDIM y schedulers** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/07-sampling.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/07-sampling.ipynb)) — 18 celdas
- **Generación condicionada: embeddings, atención y classifier-free guidance** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/08-condicionamiento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/08-condicionamiento.ipynb)) — 18 celdas
- **Difusión latente: comprimir, generar y decodificar** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/09-difusion-latente.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/09-difusion-latente.ipynb)) — 18 celdas
- **Diffusion Transformers: parches, atención y escalado** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/10-dit.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/10-dit.ipynb)) — 18 celdas
- **Flow matching y rectified flow: de ruido a dato** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/11-flow-matching.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/11-flow-matching.ipynb)) — 18 celdas
- **Generación en pocos pasos: destilación, consistencia y coste** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/12-pocos-pasos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/12-pocos-pasos.ipynb)) — 18 celdas
- **Editar en lugar de generar: máscaras, inpainting y controles** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/13-edicion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/13-edicion.ipynb)) — 18 celdas
- **Vídeo generativo: movimiento y coherencia temporal** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/14-video.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/14-video.ipynb)) — 18 celdas
- **Audio generativo: señales, espectrogramas y efectos de sonido** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/15-audio.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/15-audio.ipynb)) — 18 celdas
- **Generación 3D y coherencia geométrica** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/16-generacion-3d.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/16-generacion-3d.ipynb)) — 18 celdas
- **Evaluación y producción de sistemas generativos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb)) — 18 celdas
- **Procedencia, autenticidad y derechos del contenido generado** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/18-procedencia.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/18-procedencia.ipynb)) — 18 celdas
- **Laboratorio integrador: construir, comparar y evaluar un generador** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb)) — 18 celdas

El código se ejecuta en CPU con dependencias fijadas y verifica la identidad de los kits. El capítulo 19 compara cuatro candidatos sin usar test para seleccionarlos; ninguno supera la puerta de entrega. C18 usa OpenSSL para el ejemplo didáctico de procedencia, no una certificación C2PA.

### Facsímil 16 · Aprendizaje sobre grafos y redes neuronales de grafos (GNN)

Veinte cuadernos autónomos con ZIP exacto, experimentos CPU, controles y figuras. Desde grafos clásicos hasta GNN, recomendación, generación y un integrador temporal sobre tres instantáneas de HF//RADAR. Se conserva el rechazo experimental de la entrega; nunca se selecciona con el corte de prueba.

- **Del dato aislado al grafo: contrato, nodos y relaciones** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb)) — 18 celdas
- **Teoría de grafos y representación matricial** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/02-matrices-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/02-matrices-grafos.ipynb)) — 18 celdas
- **Centralidad, comunidades y algoritmos clásicos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb)) — 18 celdas
- **Embeddings de nodos: DeepWalk y node2vec** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb)) — 18 celdas
- **Message passing: aprender agregando vecinos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/05-message-passing.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/05-message-passing.ipynb)) — 18 celdas
- **GCN desde cero: normalización y clasificación de nodos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/06-gcn.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/06-gcn.ipynb)) — 18 celdas
- **GraphSAGE: muestreo y aprendizaje inductivo** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/07-graphsage.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/07-graphsage.ipynb)) — 18 celdas
- **GAT: atención sobre vecindarios** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/08-gat.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/08-gat.ipynb)) — 18 celdas
- **Clasificar nodos y predecir enlaces sin contaminar las particiones** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/09-tareas-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/09-tareas-grafos.ipynb)) — 18 celdas
- **Grafos heterogéneos y temporales** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb)) — 18 celdas
- **Recomendadores basados en grafos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/11-recomendadores.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/11-recomendadores.ipynb)) — 18 celdas
- **Graph Transformers: atención global, posiciones y escalabilidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/12-graph-transformers.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/12-graph-transformers.ipynb)) — 18 celdas
- **Grafos de conocimiento: triples, TransE y ComplEx** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb)) — 18 celdas
- **Aprendizaje autosupervisado: autoencoders y contraste sobre grafos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/14-autosupervisado.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/14-autosupervisado.ipynb)) — 18 celdas
- **Clasificar grafos completos: pooling, readout y aplicaciones moleculares** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb)) — 18 celdas
- **Aprendizaje geométrico: simetrías, invariancia y equivarianza** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb)) — 18 celdas
- **Expresividad y límites: Weisfeiler–Lehman, oversmoothing y oversquashing** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/17-expresividad-limites.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/17-expresividad-limites.ipynb)) — 18 celdas
- **Generación de grafos: modelos generativos y difusión discreta** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/18-generacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/18-generacion-grafos.ipynb)) — 18 celdas
- **Evaluar grafos: fugas, escalabilidad, explicabilidad y criterios de entrega** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb)) — 18 celdas
- **Lo que deberías saber: laboratorio integrador con HF//RADAR** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb)) — 20 celdas

### Facsímil 17 · Optimización matemática y toma de decisiones con IA

Dieciocho prácticas autónomas, deterministas y sin API: desde formulación, convexidad y solvers hasta riesgo y decisión basada en predicción. C18 ejecuta ajuste y validación, congela recibo y solo entonces evalúa prueba y referencia fija. Los datos son sintéticos y no acreditan un SLA real.

- **De la predicción a la decisión: contrato de optimización** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/01-prediccion-decision.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/01-prediccion-decision.ipynb)) — 19 celdas
- **Geometría de la región factible y convexidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/02-convexidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/02-convexidad.ipynb)) — 19 celdas
- **Optimización continua: gradientes, Hessianos y convergencia** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/03-gradientes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/03-gradientes.ipynb)) — 19 celdas
- **Restricciones no lineales, Lagrange y condiciones KKT** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/04-kkt.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/04-kkt.ipynb)) — 19 celdas
- **Programación lineal: del contrato al solver** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/05-programacion-lineal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/05-programacion-lineal.ipynb)) — 19 celdas
- **Dualidad y sensibilidad: cuánto vale una unidad de capacidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/06-dualidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/06-dualidad.ipynb)) — 19 celdas
- **Programación entera mixta: decisiones indivisibles** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/07-entera-mixta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/07-entera-mixta.ipynb)) — 19 celdas
- **Programación por restricciones y CP-SAT** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/08-cp-sat.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/08-cp-sat.ipynb)) — 19 celdas
- **Flujos, emparejamiento y asignación sobre grafos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/09-flujos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/09-flujos.ipynb)) — 19 celdas
- **Mochilas, presupuesto y selección de tareas** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/10-mochila.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/10-mochila.ipynb)) — 19 celdas
- **Scheduling de recursos: makespan, colas, precedencias y SLA** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/11-scheduling.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/11-scheduling.ipynb)) — 19 celdas
- **Optimización de rutas y secuencias** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/12-rutas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/12-rutas.ipynb)) — 19 celdas
- **Heurísticas, metaheurísticas y métodos híbridos** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/13-heuristicas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/13-heuristicas.ipynb)) — 19 celdas
- **Optimización multiobjetivo: coste, calidad y latencia** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/14-pareto.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/14-pareto.ipynb)) — 19 celdas
- **Optimización estocástica: escenarios y recourse** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/15-estocastica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/15-estocastica.ipynb)) — 19 celdas
- **Robustez, restricciones probabilísticas y riesgo de cola** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/16-robustez.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/16-robustez.ipynb)) — 19 celdas
- **Aprendizaje orientado a decisiones: predict-then-optimize y más allá** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb)) — 19 celdas
- **Laboratorio integrador: de la previsión de demanda a una decisión auditable** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb)) — 22 celdas

### Facsímil 18 · Aprendizaje estadístico y teoría de la generalización

Dieciocho prácticas autónomas, deterministas y sin API: desde concentración y capacidad hasta familias de estimadores, selección y cambio de distribución. C18 ejecuta ajuste y validación, congela recibo y solo entonces evalúa prueba y referencia fija. Los datos son sintéticos y no acreditan un SLA real.

- **El espejismo de la selección: aprender frente a acertar por casualidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/01-seleccion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/01-seleccion.ipynb)) — 19 celdas
- **Riesgo empírico y poblacional: concentración bajo hipótesis explícitas** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb)) — 19 celdas
- **Capacidad de una clase: VC, PAC y complejidad de Rademacher** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/03-capacidad-vc.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/03-capacidad-vc.ipynb)) — 19 celdas
- **Sesgo, varianza y error irreducible** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb)) — 19 celdas
- **Regresión lineal y mínimos cuadrados: diseño, rango e identificabilidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/05-regresion-lineal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/05-regresion-lineal.ipynb)) — 19 celdas
- **Regularización: ridge, Lasso y elastic net** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/06-regularizacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/06-regularizacion.ipynb)) — 19 celdas
- **Clasificación logística: pérdidas propias, probabilidad y decisiones** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/07-logistica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/07-logistica.ipynb)) — 19 celdas
- **Vecinos, métricas y geometría de alta dimensión** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/08-vecinos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/08-vecinos.ipynb)) — 19 celdas
- **Árboles de decisión: impureza, particiones y control de profundidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/09-arboles.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/09-arboles.ipynb)) — 19 celdas
- **Bagging y Random Forest: diversidad, bootstrap y promedios** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/10-bagging.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/10-bagging.ipynb)) — 19 celdas
- **Boosting: aproximación aditiva y descenso en espacio de funciones** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/11-boosting.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/11-boosting.ipynb)) — 19 celdas
- **Kernels y máquinas de soporte vectorial: margen y no linealidad** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/12-kernels-svm.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/12-kernels-svm.ipynb)) — 19 celdas
- **Clustering: estructura latente, objetivos e inicialización** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/13-clustering.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/13-clustering.ipynb)) — 19 celdas
- **PCA y reducción dimensional: espectro frente a señal** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/14-pca.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/14-pca.ipynb)) — 19 celdas
- **Selección de modelos: multiplicidad, validación e inferencia honesta** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb)) — 19 celdas
- **Cambio de distribución: covariate, label y concept shift** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/16-shift.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/16-shift.ipynb)) — 19 celdas
- **Incertidumbre sobre rendimiento: intervalos, grupos y cobertura** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/17-incertidumbre.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/17-incertidumbre.ipynb)) — 19 celdas
- **Laboratorio integrador: de la selección estadística a una entrega auditable** ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb)) — 22 celdas

## Qué lleva cada cuaderno

Los cuadernos de la edición 1.1 (F01–F12 y cuaderno cero) siguen esta plantilla:

1. **Portada.** Qué vas a aprender, qué prerrequisitos hace falta, cómo se usa el cuaderno y cuánto tarda.
2. **Desarrollo.** Celdas de texto y de código alternadas. Cada experimento imprime sus números y dibuja sus
   figuras, y el texto que lo interpreta va después de la salida, no antes.
3. **Pruébalo tú.** Ejercicios para cambiar datos y mirar qué pasa. Cada uno lleva una pista con el resultado
   que debería verse, y hay una celda libre para escribir.
4. **Errores comunes** y **Qué te llevas**.
5. **Ficha.** Web, autor, fecha y versión.

Los cuadernos de F13–F16 tienen su propia secuencia: preparar el kit, leer su código, ejecutarlo, interpretar la evidencia y realizar las pruebas.

Los términos técnicos que llegan del inglés (*tokens*, *logits*, *leakage*…) se explican la primera vez que
aparecen en cada cuaderno. Ninguno necesita GPU ni clave de API. En la edición 1.1 los modelos simulados están identificados; F13 entrena modelos pequeños reales. F14 utiliza series eléctricas reales y resultados de inferencia Chronos archivados y verificables offline; la reproducción de esa inferencia requiere descargar el modelo público fijado. Las carpetas
**Facsímil NN** se corresponden con los fascículos del libro. El número del nombre de cada archivo es el del
capítulo que ilustra a partir del facsímil 7; antes, es su posición en la carpeta (salvo
`11-bucle-verificador`, que lleva el número de su capítulo). La web enlaza los cuadernos por su nombre, así que
conviene no cambiarlo.

## Para quien enseña

- **[Guía para quien enseña](docs/GUIA-DOCENTE.md).** Una sección por cuaderno de la edición 1.1, que empieza con una imagen de
  este: su primera pantalla y todas sus figuras. Después dice qué debería salir de cada experimento, con las
  cifras reales; la respuesta de cada ejercicio; los tropiezos habituales; y una idea para llevarlo a clase.
  Sirve para preparar un cuaderno sin tener que ejecutarlo.
- **[Capítulos y cuadernos](docs/CAPITULOS-Y-CUADERNOS.md).** Qué cuaderno practica cada capítulo del libro,
  facsímil por facsímil, y cuáles no tienen ninguno todavía.

## Comprobar que todo sigue bien

Cada vez que se envía algo al repositorio, GitHub Actions ejecuta la misma comprobación que puedes correr tú en
local. Las comprobaciones rápidas solo necesitan Python 3.12 o posterior; para ejecutar hacen falta las
dependencias de los cuadernos y las de `requirements-dev.txt`:

```
python scripts/comprobar.py                 # formato, plantilla, pistas, enlaces, dependencias, README, tabla y guía
python scripts/comprobar.py --ejecutar      # y además ejecuta los 35 cuadernos y comprueba las cifras de la guía
python scripts/comprobar.py --solo "Facsímil 07/02-coste-error-umbral.ipynb"    # solo ese cuaderno
python scripts/comprobar_f13.py --ejecutar  # F13: ocho kits completos
python scripts/comprobar_f14.py --ejecutar  # F14: doce kits completos
python scripts/comprobar_f15.py --ejecutar  # F15: diecinueve kits completos
python scripts/comprobar_f16.py --ejecutar  # F16: veinte kits completos
python scripts/comprobar_f17.py --ejecutar  # F17: dieciocho kits completos
python scripts/comprobar_f18.py --ejecutar  # F18: dieciocho kits completos

```

La comprobación de la edición 1.1 falla si algún cuaderno no pasa la validación de `nbformat`, si le falta un bloque de la
plantilla, si su fecha o su versión no son los de la edición, si un ejercicio de «Pruébalo tú» no lleva pista, si
una celda de código pasa de 45 líneas o si el código imprime una palabra sin tilde
(`scripts/palabras_con_tilde.txt` lleva la lista). También si el índice de este README, la tabla de capítulos o
la guía no cuadran con los cuadernos, o si a un cuaderno le falta su imagen: la de su sección de la guía o la
vista previa del índice. Y con `--ejecutar`, si al ejecutarlos sale un error, un aviso o falta una cifra que la
guía dice que debería salir.

## Para cambiar un cuaderno

1. Edítalo con Jupyter o Colab y guárdalo **sin salidas**.
2. Si ha cambiado lo que imprime un experimento, actualiza el «Qué debería salir» de su sección en
   `docs/GUIA-DOCENTE.md`. Si has tocado los ejercicios, actualiza también su respuesta en la guía y la pista del
   cuaderno, que tiene que ser lo que de verdad se ve al hacerlo.
3. Si han cambiado su portada o sus figuras, renueva su imagen (la de su sección en la guía y la vista previa
   del índice de este README) con `python scripts/generar_imagenes.py --solo <cuaderno>`. Además de las
   dependencias de los cuadernos, necesita `nbconvert` y Google Chrome o Chromium.
4. Ejecuta `python scripts/comprobar.py --ejecutar`.
5. Si has cambiado un título, una duración, el número de celdas, los capítulos que cita la portada o has añadido
   un cuaderno, ejecuta `python scripts/generar_readme.py` y `python scripts/generar_tabla.py` para regenerar el
   índice y la tabla de capítulos.
6. Si toca una edición nueva, cambia `VERSION` y `FECHA` en `scripts/comprobar.py` y la fecha y la versión de la
   cita y de la ficha de cada cuaderno; la comprobación avisa de las que se queden atrás.
