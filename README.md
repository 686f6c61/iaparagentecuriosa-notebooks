# Cuadernos de «Inteligencia artificial para gente curiosa»

[![Comprobar cuadernos](https://github.com/686f6c61/iaparagentecuriosa-notebooks/actions/workflows/cuadernos.yml/badge.svg)](https://github.com/686f6c61/iaparagentecuriosa-notebooks/actions/workflows/cuadernos.yml)

Cuadernos interactivos de Jupyter y Google Colab que acompañan a
**[Inteligencia artificial para gente curiosa](https://iaparagentecuriosa.com/)**.
El libro explica la teoría; aquí puedes reproducir los experimentos, variar el contrato y comprobar
qué aprende realmente un sistema de IA. No necesitas una API de pago ni una GPU.

Este es el repositorio público de cuadernos del libro, no la implementación de la web. El
[catálogo de laboratorios](https://iaparagentecuriosa.com/laboratorios/), el
[glosario](https://iaparagentecuriosa.com/glosario/) y la
[bibliografía](https://iaparagentecuriosa.com/bibliografia/) están en la web del proyecto.

- **Autor:** @686f6c61.
- **Ediciones:** F01–F12 conservan la edición revisada 1.1 (12/12/2026); las series autónomas desde F13
  tienen su propio contrato experimental y fecha. Consulta el [historial de cambios](CHANGELOG.md).
- **Licencias:** MIT para código y scripts ([LICENSE](LICENSE)); texto y figuras originales, CC BY 4.0
  ([licencia del libro](https://iaparagentecuriosa.com/licencia/)). Los datos de terceros conservan la
  atribución y las condiciones declaradas por cada kit.

## Cómo abrir un cuaderno

**En Google Colab.** Usa «abrir en Colab» en el índice. Necesitas una cuenta de Google y un entorno de
ejecución CPU. No se presupone que Colab tenga todas las versiones: los kits autónomos verifican
e instalan sus dependencias declaradas. Si hay una versión incompatible cargada, reinicia el entorno
antes de continuar. El primer arranque puede necesitar Internet para instalar paquetes.

**En tu ordenador.** Lo más sencillo es usar Python 3.12 en un entorno virtual limpio. Clona el repositorio:

```bash
git clone https://github.com/686f6c61/iaparagentecuriosa-notebooks.git
cd iaparagentecuriosa-notebooks
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install notebook
```

En Windows puedes usar WSL para las prácticas con Make; en macOS/Linux comprueba que tienes
`make` disponible. Para los cuadernos de la edición 1.1, instala sus dependencias comunes:

```bash
python -m pip install -r requirements.txt
jupyter notebook "Facsímil 07/02-coste-error-umbral.ipynb"
```

Si solo vas a utilizar una práctica, instala únicamente sus paquetes de índice. PyTorch es un paquete voluminoso y no se necesita en todas las prácticas. En Linux, si vas a hacer
mini-GPT, puedes instalar primero la variante CPU oficial: `python -m pip install torch --index-url
https://download.pytorch.org/whl/cpu`. Para los kits autónomos, respeta la versión exacta declarada en el
índice y la instalación que ejecuta el propio cuaderno.

**Desde F13, los cuadernos son autónomos.** Cada uno trae el ZIP exacto del laboratorio,
comprueba su SHA-256, lo extrae en una carpeta aislada y usa sus requisitos fijados. No instales todos
los paquetes de todos los kits en un único entorno por defecto. Abre, por ejemplo:

```bash
jupyter notebook "Facsímil 19/19-hmc-nuts.ipynb"
```

El propio cuaderno instala/verifica las dependencias de su kit (en este ejemplo PyMC 6.5.1,
ArviZ 1.4.0, NumPy y SciPy). En F19.19 y F19.21 se ejecuta NUTS real; F19.22 usa ArviZ
para diagnósticos Gibbs. F15.18 requiere OpenSSL 3.0+ para las pruebas Ed25519.
F14.08 ofrece una vía opcional que descarga el checkpoint público fijado de Chronos;
el recorrido base comprueba las predicciones archivadas sin descargar pesos. Si tienes los paquetes
ya instalados, los kits base no necesitan llamadas de red a modelos ni credenciales.

**En los dos casos**, ejecuta las celdas de arriba abajo (Colab: *Entorno de ejecución → Ejecutar todas*).
Los archivos se distribuyen sin salidas: los números y las figuras aparecen al ejecutar.
Si cambias la configuración, cambian; y las cifras de punto flotante o MCMC pueden variar entre
plataformas. Conserva los resultados de referencia por separado. Empieza por
[Antes de empezar](00-antes-de-empezar.ipynb) si nunca has utilizado Jupyter.

## Índice

<!-- índice: generado por scripts/generar_readme.py; no editar a mano -->

**151 cuadernos vinculados a los 19 fascículos más el cuaderno cero: 152 archivos en total.**
De 230 capítulos, 165 tienen al menos un cuaderno y 65 no tienen uno específico; 117 cuadernos son kits autónomos. Consulta la [correspondencia completa de capítulos](docs/CAPITULOS-Y-CUADERNOS.md).

El índice incluye celdas, capítulos y dependencias reales; en los kits autónomos las versiones se leen del ZIP incorporado, no de una lista manual. Las duraciones y vistas previas históricas corresponden solo a la edición 1.1. Los kits nuevos generan su evidencia al ejecutarse.

| Fascículo | Capítulos | Con cuaderno | Cuadernos en este índice |
|---|---:|---:|---:|
| [Facsímil 01 · Los cimientos](https://iaparagentecuriosa.com/fasciculo-01/) | 12 | 7 | [3](#fasciculo-01) |
| [Facsímil 02 · Inteligencia clásica](https://iaparagentecuriosa.com/fasciculo-02/) | 12 | 9 | [4](#fasciculo-02) |
| [Facsímil 03 · Arquitecturas y modelos](https://iaparagentecuriosa.com/fasciculo-03/) | 8 | 6 | [4](#fasciculo-03) |
| [Facsímil 04 · La caja de herramientas](https://iaparagentecuriosa.com/fasciculo-04/) | 13 | 2 | [2](#fasciculo-04) |
| [Facsímil 05 · Agentes y orquestación](https://iaparagentecuriosa.com/fasciculo-05/) | 12 | 4 | [3](#fasciculo-05) |
| [Facsímil 06 · Construir y operar](https://iaparagentecuriosa.com/fasciculo-06/) | 10 | 2 | [2](#fasciculo-06) |
| [Facsímil 07 · Evaluar, calibrar e interpretar](https://iaparagentecuriosa.com/fasciculo-07/) | 6 | 2 | [2](#fasciculo-07) |
| [Facsímil 08 · La ciencia de los datos](https://iaparagentecuriosa.com/fasciculo-08/) | 8 | 3 | [2](#fasciculo-08) |
| [Facsímil 09 · Seguridad, privacidad y gobernanza](https://iaparagentecuriosa.com/fasciculo-09/) | 5 | 2 | [2](#fasciculo-09) |
| [Facsímil 10 · Aprendizaje por refuerzo](https://iaparagentecuriosa.com/fasciculo-10/) | 8 | 2 | [2](#fasciculo-10) |
| [Facsímil 11 · IA multimodal y sistemas que perciben](https://iaparagentecuriosa.com/fasciculo-11/) | 12 | 3 | [2](#fasciculo-11) |
| [Facsímil 12 · Lógica, conocimiento e incertidumbre](https://iaparagentecuriosa.com/fasciculo-12/) | 7 | 6 | [6](#fasciculo-12) |
| [Facsímil 13 · Entrenamiento y adaptación de modelos](https://iaparagentecuriosa.com/fasciculo-13/) | 8 | 8 | [8](#fasciculo-13) |
| [Facsímil 14 · Series temporales y predicción](https://iaparagentecuriosa.com/fasciculo-14/) | 12 | 12 | [12](#fasciculo-14) |
| [Facsímil 15 · IA generativa más allá del texto: imagen, vídeo y audio](https://iaparagentecuriosa.com/fasciculo-15/) | 19 | 19 | [19](#fasciculo-15) |
| [Facsímil 16 · Aprendizaje sobre grafos y redes neuronales de grafos (GNN)](https://iaparagentecuriosa.com/fasciculo-16/) | 20 | 20 | [20](#fasciculo-16) |
| [Facsímil 17 · Optimización matemática y toma de decisiones con IA](https://iaparagentecuriosa.com/fasciculo-17/) | 18 | 18 | [18](#fasciculo-17) |
| [Facsímil 18 · Aprendizaje estadístico y teoría de la generalización](https://iaparagentecuriosa.com/fasciculo-18/) | 18 | 18 | [18](#fasciculo-18) |
| [Facsímil 19 · Aprendizaje probabilístico e inferencia bayesiana](https://iaparagentecuriosa.com/fasciculo-19/) | 22 | 22 | [22](#fasciculo-19) |

### Antes de empezar

- **Antes de empezar: cómo usar estos cuadernos** — 5 minutos · 22 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/00-antes-de-empezar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/00-antes-de-empezar.ipynb))

<a href="docs/img/00-antes-de-empezar.webp"><img src="docs/img/min/00-antes-de-empezar.webp" width="32%" align="top" alt="Antes de empezar: cómo usar estos cuadernos (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-01"></a>

### Facsímil 01 · Los cimientos

- **Una red neuronal a mano, con NumPy** — cap. 4 a 7 · 20 minutos · 40 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/02-red-neuronal-a-mano.ipynb))
- **Entrenamiento vs inferencia: el sobreajuste, en directo** — cap. 10 · 18 minutos · 26 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/03-sobreajuste-en-directo.ipynb))
- **Machine learning clásico que decide de verdad** — caps. 11 y 2 · 18 minutos · 34 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2001/04-ml-clasico-que-decide.ipynb))

<a href="docs/img/02-red-neuronal-a-mano.webp"><img src="docs/img/min/02-red-neuronal-a-mano.webp" width="32%" align="top" alt="Una red neuronal a mano, con NumPy (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-sobreajuste-en-directo.webp"><img src="docs/img/min/03-sobreajuste-en-directo.webp" width="32%" align="top" alt="Entrenamiento vs inferencia: el sobreajuste, en directo (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-ml-clasico-que-decide.webp"><img src="docs/img/min/04-ml-clasico-que-decide.webp" width="32%" align="top" alt="Machine learning clásico que decide de verdad (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-02"></a>

### Facsímil 02 · Inteligencia clásica

- **Buscar en un mapa: BFS, DFS, coste uniforme y A\*** — cap. 1 a 3 · 18 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/01-busqueda-bfs-dfs-ucs-astar.ipynb))
- **Sudoku como CSP: fuerza bruta frente a propagación** — cap. 5 a 7 · 15 minutos · 41 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/02-sudoku-como-csp.ipynb))
- **Planificar de verdad: el mundo de bloques** — cap. 9 y 10 · 15 minutos · 36 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/03-planificacion-mundo-bloques.ipynb))
- **Decidir contra alguien: minimax y poda alfa-beta** — cap. 11 · 15 minutos · 34 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2002/04-minimax-alfa-beta.ipynb))

<a href="docs/img/01-busqueda-bfs-dfs-ucs-astar.webp"><img src="docs/img/min/01-busqueda-bfs-dfs-ucs-astar.webp" width="32%" align="top" alt="Buscar en un mapa: BFS, DFS, coste uniforme y A* (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-sudoku-como-csp.webp"><img src="docs/img/min/02-sudoku-como-csp.webp" width="32%" align="top" alt="Sudoku como CSP: fuerza bruta frente a propagación (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-planificacion-mundo-bloques.webp"><img src="docs/img/min/03-planificacion-mundo-bloques.webp" width="32%" align="top" alt="Planificar de verdad: el mundo de bloques (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-minimax-alfa-beta.webp"><img src="docs/img/min/04-minimax-alfa-beta.webp" width="32%" align="top" alt="Decidir contra alguien: minimax y poda alfa-beta (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-03"></a>

### Facsímil 03 · Arquitecturas y modelos

- **Atención a mano: Q, K, V y la máscara causal** — cap. 2 y 3 · 18 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/01-atencion-a-mano.ipynb))
- **Cómo elige palabras un LLM: temperatura, top-k y top-p** — cap. 4 · 18 minutos · 35 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/02-sampling-temperatura-topk-topp.ipynb))
- **Cuantización: cómo cabe un modelo gigante en tu portátil** — cap. 6 y 7 · 16 minutos · 33 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/03-cuantizacion-que-se-pierde.ipynb))
- **Un mini-GPT desde cero: constrúyelo y míralo pensar** — cap. 1 a 4 · 10 a 15 minutos · 35 celdas · `matplotlib`, `torch` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2003/04-mini-gpt-desde-cero.ipynb))

<a href="docs/img/01-atencion-a-mano.webp"><img src="docs/img/min/01-atencion-a-mano.webp" width="32%" align="top" alt="Atención a mano: Q, K, V y la máscara causal (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-sampling-temperatura-topk-topp.webp"><img src="docs/img/min/02-sampling-temperatura-topk-topp.webp" width="32%" align="top" alt="Cómo elige palabras un LLM: temperatura, top-k y top-p (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-cuantizacion-que-se-pierde.webp"><img src="docs/img/min/03-cuantizacion-que-se-pierde.webp" width="32%" align="top" alt="Cuantización: cómo cabe un modelo gigante en tu portátil (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-mini-gpt-desde-cero.webp"><img src="docs/img/min/04-mini-gpt-desde-cero.webp" width="32%" align="top" alt="Un mini-GPT desde cero: constrúyelo y míralo pensar (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-04"></a>

### Facsímil 04 · La caja de herramientas

- **Tokens, contexto y coste: la factura de un LLM** — cap. 3 · 18 minutos · 34 celdas · `matplotlib`, `numpy`, `tiktoken` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/01-tokens-contexto-coste.ipynb))
- **Salidas estructuradas: que el modelo rellene tu formulario** — cap. 2 · 18 minutos · 33 celdas · `pydantic` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2004/05-salidas-estructuradas.ipynb))

<a href="docs/img/01-tokens-contexto-coste.webp"><img src="docs/img/min/01-tokens-contexto-coste.webp" width="32%" align="top" alt="Tokens, contexto y coste: la factura de un LLM (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-salidas-estructuradas.webp"><img src="docs/img/min/05-salidas-estructuradas.webp" width="32%" align="top" alt="Salidas estructuradas: que el modelo rellene tu formulario (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-05"></a>

### Facsímil 05 · Agentes y orquestación

- **Un agente ReAct mínimo, paso a paso** — cap. 2, 3 y 5 · 16 minutos · 33 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/01-agente-react-minimo.ipynb))
- **Function calling: el contrato entre el modelo y tus herramientas** — cap. 3 · 16 minutos · 34 celdas · `pydantic` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/03-function-calling-contratos.ipynb))
- **El bucle con verificador: optimizar código probando, midiendo y quedándote con lo mejor** — cap. 11 · 15 minutos · 38 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2005/11-bucle-verificador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2005/11-bucle-verificador.ipynb))

<a href="docs/img/01-agente-react-minimo.webp"><img src="docs/img/min/01-agente-react-minimo.webp" width="32%" align="top" alt="Un agente ReAct mínimo, paso a paso (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-function-calling-contratos.webp"><img src="docs/img/min/03-function-calling-contratos.webp" width="32%" align="top" alt="Function calling: el contrato entre el modelo y tus herramientas (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/11-bucle-verificador.webp"><img src="docs/img/min/11-bucle-verificador.webp" width="32%" align="top" alt="El bucle con verificador: optimizar código probando, midiendo y quedándote con lo mejor (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-06"></a>

### Facsímil 06 · Construir y operar

- **Observabilidad: la caja negra que sí puedes mirar** — cap. 4 · 18 minutos · 34 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/01-observabilidad-servicio.ipynb))
- **Routing, fallback y presupuesto: el modelo adecuado para cada tarea** — cap. 5 · 18 minutos · 29 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2006/02-routing-fallback-presupuesto.ipynb))

<a href="docs/img/01-observabilidad-servicio.webp"><img src="docs/img/min/01-observabilidad-servicio.webp" width="32%" align="top" alt="Observabilidad: la caja negra que sí puedes mirar (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-routing-fallback-presupuesto.webp"><img src="docs/img/min/02-routing-fallback-presupuesto.webp" width="32%" align="top" alt="Routing, fallback y presupuesto: el modelo adecuado para cada tarea (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-07"></a>

### Facsímil 07 · Evaluar, calibrar e interpretar

- **El coste del error: dónde poner el umbral** — cap. 2 · 18 minutos · 33 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/02-coste-error-umbral.ipynb))
- **Calibración: cuando el modelo dice «90%», ¿es un 90%?** — cap. 5 · 18 minutos · 32 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2007/05-calibracion-probabilidades.ipynb))

<a href="docs/img/02-coste-error-umbral.webp"><img src="docs/img/min/02-coste-error-umbral.webp" width="32%" align="top" alt="El coste del error: dónde poner el umbral (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-calibracion-probabilidades.webp"><img src="docs/img/min/05-calibracion-probabilidades.webp" width="32%" align="top" alt="Calibración: cuando el modelo dice «90%», ¿es un 90%? (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-08"></a>

### Facsímil 08 · La ciencia de los datos

- **Leakage: cómo te engañas sin querer (y crees que tu modelo es genial)** — cap. 2 y 3 · 20 minutos · 31 celdas · `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/02-leakage-como-te-enganas.ipynb))
- **Slices y sesgo: el promedio miente** — cap. 5 · 18 minutos · 26 celdas · `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2008/05-slices-sesgo-el-promedio-miente.ipynb))

<a href="docs/img/02-leakage-como-te-enganas.webp"><img src="docs/img/min/02-leakage-como-te-enganas.webp" width="32%" align="top" alt="Leakage: cómo te engañas sin querer (y crees que tu modelo es genial) (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-slices-sesgo-el-promedio-miente.webp"><img src="docs/img/min/05-slices-sesgo-el-promedio-miente.webp" width="32%" align="top" alt="Slices y sesgo: el promedio miente (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-09"></a>

### Facsímil 09 · Seguridad, privacidad y gobernanza

- **Minimizar y anonimizar: tratar datos personales con cabeza** — cap. 2 · 18 minutos · 30 celdas · `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/02-minimizar-anonimizar-pii.ipynb))
- **Inyección de prompt: cuando el dato te da órdenes** — cap. 3 · 18 minutos · 31 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2009/03-inyeccion-de-prompt.ipynb))

<a href="docs/img/02-minimizar-anonimizar-pii.webp"><img src="docs/img/min/02-minimizar-anonimizar-pii.webp" width="32%" align="top" alt="Minimizar y anonimizar: tratar datos personales con cabeza (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-inyeccion-de-prompt.webp"><img src="docs/img/min/03-inyeccion-de-prompt.webp" width="32%" align="top" alt="Inyección de prompt: cuando el dato te da órdenes (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-10"></a>

### Facsímil 10 · Aprendizaje por refuerzo

- **Aprender a decidir: MDP, Bellman y un mundo de casillas** — cap. 1 · 18 minutos · 31 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/01-mdp-gridworld-bellman.ipynb))
- **Explorar o explotar: el dilema de los bandidos** — cap. 3 · 18 minutos · 30 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2010/03-bandits-explorar-explotar.ipynb))

<a href="docs/img/01-mdp-gridworld-bellman.webp"><img src="docs/img/min/01-mdp-gridworld-bellman.webp" width="32%" align="top" alt="Aprender a decidir: MDP, Bellman y un mundo de casillas (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-bandits-explorar-explotar.webp"><img src="docs/img/min/03-bandits-explorar-explotar.webp" width="32%" align="top" alt="Explorar o explotar: el dilema de los bandidos (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-11"></a>

### Facsímil 11 · IA multimodal y sistemas que perciben

- **De píxeles a patches: cómo una imagen entra en un Transformer** — cap. 2 · 18 minutos · 32 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/02-de-pixeles-a-patches.ipynb))
- **Buscar imágenes por su contenido: el germen de la búsqueda multimodal** — cap. 3 y 4 · 18 minutos · 30 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2011/03-buscar-imagenes-por-contenido.ipynb))

<a href="docs/img/02-de-pixeles-a-patches.webp"><img src="docs/img/min/02-de-pixeles-a-patches.webp" width="32%" align="top" alt="De píxeles a patches: cómo una imagen entra en un Transformer (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-buscar-imagenes-por-contenido.webp"><img src="docs/img/min/03-buscar-imagenes-por-contenido.webp" width="32%" align="top" alt="Buscar imágenes por su contenido: el germen de la búsqueda multimodal (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-12"></a>

### Facsímil 12 · Lógica, conocimiento e incertidumbre

- **Lógica y resolución: razonar con reglas, no con datos** — cap. 1 · 25 minutos · 42 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/01-logica-y-resolucion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/01-logica-y-resolucion.ipynb))
- **Bayes y redes bayesianas: razonar con probabilidades** — cap. 2 · 20 minutos · 38 celdas · `matplotlib`, `numpy`, `scikit-learn` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/02-bayes-y-redes-bayesianas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/02-bayes-y-redes-bayesianas.ipynb))
- **Lógica difusa: cuando «verdadero» y «falso» no bastan** — cap. 3 · 15 minutos · 34 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/03-logica-difusa.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/03-logica-difusa.ipynb))
- **Sistemas expertos: encadenamiento hacia delante y hacia atrás** — cap. 4 · 15 minutos · 34 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/04-encadenamiento-sistemas-expertos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/04-encadenamiento-sistemas-expertos.ipynb))
- **Razonamiento causal: correlación no es causa** — cap. 5 · 25 minutos · 37 celdas · `matplotlib`, `numpy` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/05-razonamiento-causal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/05-razonamiento-causal.ipynb))
- **Razonamiento no monótono: retractarse cuando llega un dato nuevo** — cap. 6 · 30 minutos · 35 celdas · `matplotlib` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2012/06-razonamiento-no-monotono.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2012/06-razonamiento-no-monotono.ipynb))

<a href="docs/img/01-logica-y-resolucion.webp"><img src="docs/img/min/01-logica-y-resolucion.webp" width="32%" align="top" alt="Lógica y resolución: razonar con reglas, no con datos (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/02-bayes-y-redes-bayesianas.webp"><img src="docs/img/min/02-bayes-y-redes-bayesianas.webp" width="32%" align="top" alt="Bayes y redes bayesianas: razonar con probabilidades (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/03-logica-difusa.webp"><img src="docs/img/min/03-logica-difusa.webp" width="32%" align="top" alt="Lógica difusa: cuando «verdadero» y «falso» no bastan (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/04-encadenamiento-sistemas-expertos.webp"><img src="docs/img/min/04-encadenamiento-sistemas-expertos.webp" width="32%" align="top" alt="Sistemas expertos: encadenamiento hacia delante y hacia atrás (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/05-razonamiento-causal.webp"><img src="docs/img/min/05-razonamiento-causal.webp" width="32%" align="top" alt="Razonamiento causal: correlación no es causa (cómo se ve al abrirlo y las figuras que dibuja)"></a> <a href="docs/img/06-razonamiento-no-monotono.webp"><img src="docs/img/min/06-razonamiento-no-monotono.webp" width="32%" align="top" alt="Razonamiento no monótono: retractarse cuando llega un dato nuevo (cómo se ve al abrirlo y las figuras que dibuja)"></a>

<a name="fasciculo-13"></a>

### Facsímil 13 · Entrenamiento y adaptación de modelos

- **Antes de entrenar: datos, contrato y referencias** — cap. 1 · 14 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/01-contrato-experimento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/01-contrato-experimento.ipynb))
- **Del texto a los lotes: tokenizador y contrato de entrenamiento** — cap. 2 · 12 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/02-tokenizador-lotes.ipynb))
- **Entrenar un micro-Transformer: del lote a la curva de aprendizaje** — cap. 3 · 16 celdas · `torch==2.16.0`, `safetensors==0.8.0`, `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/03-micro-transformer.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/03-micro-transformer.ipynb))
- **Checkpoints y una ejecución que se puede reanudar** — cap. 4 · 14 celdas · `torch==2.16.0`, `safetensors==0.8.0`, `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/04-checkpoints-reanudacion.ipynb))
- **Adaptar un modelo: ajuste supervisado y LoRA** — cap. 5 · 16 celdas · `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/05-sft-lora.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/05-sft-lora.ipynb))
- **Memoria, precisión y entrenamiento distribuido** — cap. 6 · 16 celdas · `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/06-memoria-precision-distribuido.ipynb))
- **Sobreajuste, olvido y regresiones** — cap. 7 · 16 celdas · `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/07-sobreajuste-olvido-regresiones.ipynb))
- **Lo que deberías saber: entrenamiento, adaptación y laboratorio integrador** — cap. 8 · 16 celdas · `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2013/08-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-13). Valida y ejecuta la serie con `python scripts/comprobar_f13.py --ejecutar`.

<a name="fasciculo-14"></a>

### Facsímil 14 · Series temporales y predicción

- **Anatomía de una serie temporal** — cap. 1 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/01-anatomia-serie.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/01-anatomia-serie.ipynb))
- **Calidad del dato, frecuencia, calendarios y valores ausentes** — cap. 2 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/02-calidad-tiempo.ipynb))
- **Tendencia, estacionalidad y descomposición** — cap. 3 · 18 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `statsmodels==0.15.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/03-tendencia-estacionalidad.ipynb))
- **Ventanas, variables exógenas y fuga de información** — cap. 4 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/04-ventanas-fuga.ipynb))
- **Modelos clásicos: naïve, ETS, ARIMA y SARIMA** — cap. 5 · 18 celdas · `numpy==2.5.5`, `statsmodels==0.15.0`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/05-modelos-clasicos.ipynb))
- **Machine learning: regresión y árboles de decisión** — cap. 6 · 18 celdas · `numpy==2.5.5`, `scikit-learn==1.10.0`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/06-machine-learning.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/06-machine-learning.ipynb))
- **Redes neuronales: LSTM, TCN y Transformers** — cap. 7 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/07-redes-neuronales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/07-redes-neuronales.ipynb))
- **Modelos fundacionales: Chronos y comparación zero-shot** — cap. 8 · 19 celdas · `numpy==2.5.5`, `torch==2.16.0`, `chronos-forecasting==3.0.0`, `transformers==5.27.1`, `huggingface_hub==2.8.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/08-modelos-fundacionales.ipynb))
- **Predicción multivariante y jerárquica** — cap. 9 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/09-multivariante-jerarquica.ipynb))
- **Detección de anomalías y cambios de régimen** — cap. 10 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/10-anomalias-regimen.ipynb))
- **Backtesting, intervalos de predicción, calibración y monitorización** — cap. 11 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/11-evaluacion-monitorizacion.ipynb))
- **Laboratorio integrador: predicción eléctrica real a 24 horas** — cap. 12 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2014/12-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-14). Valida y ejecuta la serie con `python scripts/comprobar_f14.py --ejecutar`.

<a name="fasciculo-15"></a>

### Facsímil 15 · IA generativa más allá del texto: imagen, vídeo y audio

- **Distribuciones conjuntas, marginales y colapso** — cap. 1 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/01-generar-distribuciones.ipynb))
- **Auditar el contrato train y validación de F15** — cap. 2 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/02-datos-contrato.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/02-datos-contrato.ipynb))
- **Reconstrucción, regularización variacional y cuantización** — cap. 3 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/03-espacios-latentes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/03-espacios-latentes.ipynb))
- **Probabilidad causal de tokens y adversario bidimensional** — cap. 4 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/04-gan-autoregresivos.ipynb))
- **Difusión hacia delante comprobada mediante momentos gaussianos** — cap. 5 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/05-difusion-forward.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/05-difusion-forward.ipynb))
- **Entrenar un microdenoiser incondicional y medirlo sin selección visual** — cap. 6 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/06-denoiser-unet.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/06-denoiser-unet.ipynb))
- **Comparar DDPM y DDIM sobre el mismo checkpoint y ruido inicial** — cap. 7 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/07-sampling.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/07-sampling.ipynb))
- **Generación condicionada: embeddings, atención y classifier-free guidance** — cap. 8 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/08-condicionamiento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/08-condicionamiento.ipynb))
- **Difusión latente: comprimir, generar y decodificar** — cap. 9 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/09-difusion-latente.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/09-difusion-latente.ipynb))
- **Diffusion Transformers: parches, atención y escalado** — cap. 10 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/10-dit.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/10-dit.ipynb))
- **Entrenar un campo condicional y recorrerlo con Euler** — cap. 11 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/11-flow-matching.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/11-flow-matching.ipynb))
- **Comparar solvers y destilar un alumno de un paso** — cap. 12 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/12-pocos-pasos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/12-pocos-pasos.ipynb))
- **Editar un agujero sin alterar la región conocida** — cap. 13 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/13-edicion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/13-edicion.ipynb))
- **Vídeo generativo: movimiento y coherencia temporal** — cap. 14 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/14-video.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/14-video.ipynb))
- **Audio generativo: señales, espectrogramas y efectos de sonido** — cap. 15 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/15-audio.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/15-audio.ipynb))
- **Generación 3D y coherencia geométrica** — cap. 16 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/16-generacion-3d.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/16-generacion-3d.ipynb))
- **Evaluación y producción de sistemas generativos** — cap. 17 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/17-evaluacion-produccion.ipynb))
- **Procedencia, autenticidad y derechos del contenido generado** — cap. 18 · 18 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/18-procedencia.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/18-procedencia.ipynb))
- **Kit F15 C19: comparación y prueba independiente de un generador** — cap. 19 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `safetensors==0.8.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2015/19-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-15). Valida y ejecuta la serie con `python scripts/comprobar_f15.py --ejecutar`.

<a name="fasciculo-16"></a>

### Facsímil 16 · Aprendizaje sobre grafos y redes neuronales de grafos (GNN)

- **Del dato aislado al grafo: contrato, nodos y relaciones** — cap. 1 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/01-del-dato-al-grafo.ipynb))
- **Teoría de grafos y representación matricial** — cap. 2 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/02-matrices-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/02-matrices-grafos.ipynb))
- **Centralidad, comunidades y algoritmos clásicos** — cap. 3 · 18 celdas · `numpy==2.5.5`, `networkx==3.7`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/03-centralidad-comunidades.ipynb))
- **Embeddings de nodos: DeepWalk y node2vec** — cap. 4 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/04-embeddings-nodos.ipynb))
- **Message passing: aprender agregando vecinos** — cap. 5 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/05-message-passing.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/05-message-passing.ipynb))
- **GCN desde cero: normalización y clasificación de nodos** — cap. 6 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/06-gcn.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/06-gcn.ipynb))
- **GraphSAGE: muestreo y aprendizaje inductivo** — cap. 7 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/07-graphsage.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/07-graphsage.ipynb))
- **GAT: atención sobre vecindarios** — cap. 8 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/08-gat.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/08-gat.ipynb))
- **Clasificar nodos y predecir enlaces sin contaminar las particiones** — cap. 9 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/09-tareas-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/09-tareas-grafos.ipynb))
- **Grafos heterogéneos y temporales** — cap. 10 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/10-heterogeneos-temporales.ipynb))
- **Recomendadores basados en grafos** — cap. 11 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/11-recomendadores.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/11-recomendadores.ipynb))
- **Graph Transformers: atención global, posiciones y escalabilidad** — cap. 12 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/12-graph-transformers.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/12-graph-transformers.ipynb))
- **Grafos de conocimiento: triples, TransE y ComplEx** — cap. 13 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/13-grafos-conocimiento.ipynb))
- **Aprendizaje autosupervisado: autoencoders y contraste sobre grafos** — cap. 14 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/14-autosupervisado.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/14-autosupervisado.ipynb))
- **Clasificar grafos completos: pooling, readout y aplicaciones moleculares** — cap. 15 · 18 celdas · `numpy==2.5.5`, `torch==2.16.0`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/15-clasificacion-grafos.ipynb))
- **Aprendizaje geométrico: simetrías, invariancia y equivarianza** — cap. 16 · 18 celdas · `numpy==2.5.5`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/16-geometria-equivarianza.ipynb))
- **Expresividad y límites: Weisfeiler–Lehman, oversmoothing y oversquashing** — cap. 17 · 18 celdas · `numpy==2.5.5`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/17-expresividad-limites.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/17-expresividad-limites.ipynb))
- **Generación de grafos: modelos generativos y difusión discreta** — cap. 18 · 18 celdas · `numpy==2.5.5`, `networkx==3.7` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/18-generacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/18-generacion-grafos.ipynb))
- **Evaluar grafos: fugas, escalabilidad, explicabilidad y criterios de entrega** — cap. 19 · 18 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/19-evaluacion-grafos.ipynb))
- **Lo que deberías saber: laboratorio integrador con HF//RADAR** — cap. 20 · 20 celdas · `numpy==2.5.5`, `torch==2.16.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2016/20-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-16). Valida y ejecuta la serie con `python scripts/comprobar_f16.py --ejecutar`.

<a name="fasciculo-17"></a>

### Facsímil 17 · Optimización matemática y toma de decisiones con IA

- **De la predicción a la decisión: contrato de optimización** — cap. 1 · 19 celdas · solo biblioteca estándar ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/01-prediccion-decision.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/01-prediccion-decision.ipynb))
- **Geometría de la región factible y convexidad** — cap. 2 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/02-convexidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/02-convexidad.ipynb))
- **Optimización continua: gradientes, Hessianos y convergencia** — cap. 3 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/03-gradientes.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/03-gradientes.ipynb))
- **Restricciones no lineales, Lagrange y condiciones KKT** — cap. 4 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/04-kkt.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/04-kkt.ipynb))
- **Programación lineal: del contrato al solver** — cap. 5 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/05-programacion-lineal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/05-programacion-lineal.ipynb))
- **Dualidad y sensibilidad: cuánto vale una unidad de capacidad** — cap. 6 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/06-dualidad.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/06-dualidad.ipynb))
- **Programación entera mixta: decisiones indivisibles** — cap. 7 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/07-entera-mixta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/07-entera-mixta.ipynb))
- **Programación por restricciones y CP-SAT** — cap. 8 · 19 celdas · `numpy==2.5.5`, `ortools==9.15.6755` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/08-cp-sat.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/08-cp-sat.ipynb))
- **Flujos, emparejamiento y asignación sobre grafos** — cap. 9 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/09-flujos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/09-flujos.ipynb))
- **Mochilas, presupuesto y selección de tareas** — cap. 10 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/10-mochila.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/10-mochila.ipynb))
- **Scheduling de recursos: makespan, colas, precedencias y SLA** — cap. 11 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/11-scheduling.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/11-scheduling.ipynb))
- **Optimización de rutas y secuencias** — cap. 12 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/12-rutas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/12-rutas.ipynb))
- **Heurísticas, metaheurísticas y métodos híbridos** — cap. 13 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/13-heuristicas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/13-heuristicas.ipynb))
- **Optimización multiobjetivo: coste, calidad y latencia** — cap. 14 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/14-pareto.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/14-pareto.ipynb))
- **Optimización estocástica: escenarios y recourse** — cap. 15 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/15-estocastica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/15-estocastica.ipynb))
- **Robustez, restricciones probabilísticas y riesgo de cola** — cap. 16 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/16-robustez.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/16-robustez.ipynb))
- **Aprendizaje orientado a decisiones: predict-then-optimize y más allá** — cap. 17 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/17-aprendizaje-decisiones.ipynb))
- **Laboratorio integrador: de la previsión de demanda a una decisión auditable** — cap. 18 · 22 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2017/18-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-17). Valida y ejecuta la serie con `python scripts/comprobar_f17.py --ejecutar`.

<a name="fasciculo-18"></a>

### Facsímil 18 · Aprendizaje estadístico y teoría de la generalización

- **El espejismo de la selección: aprender frente a acertar por casualidad** — cap. 1 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/01-seleccion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/01-seleccion.ipynb))
- **Riesgo empírico y poblacional: concentración bajo hipótesis explícitas** — cap. 2 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/02-riesgo-concentracion.ipynb))
- **Capacidad de una clase: VC, PAC y complejidad de Rademacher** — cap. 3 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/03-capacidad-vc.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/03-capacidad-vc.ipynb))
- **Sesgo, varianza y error irreducible** — cap. 4 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/04-sesgo-varianza.ipynb))
- **Regresión lineal y mínimos cuadrados: diseño, rango e identificabilidad** — cap. 5 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/05-regresion-lineal.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/05-regresion-lineal.ipynb))
- **Regularización: ridge, Lasso y elastic net** — cap. 6 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/06-regularizacion.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/06-regularizacion.ipynb))
- **Clasificación logística: pérdidas propias, probabilidad y decisiones** — cap. 7 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/07-logistica.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/07-logistica.ipynb))
- **Vecinos, métricas y geometría de alta dimensión** — cap. 8 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/08-vecinos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/08-vecinos.ipynb))
- **Árboles de decisión: impureza, particiones y control de profundidad** — cap. 9 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/09-arboles.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/09-arboles.ipynb))
- **Bagging y Random Forest: diversidad, bootstrap y promedios** — cap. 10 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/10-bagging.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/10-bagging.ipynb))
- **Boosting: aproximación aditiva y descenso en espacio de funciones** — cap. 11 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/11-boosting.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/11-boosting.ipynb))
- **Kernels y máquinas de soporte vectorial: margen y no linealidad** — cap. 12 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/12-kernels-svm.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/12-kernels-svm.ipynb))
- **Clustering: estructura latente, objetivos e inicialización** — cap. 13 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/13-clustering.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/13-clustering.ipynb))
- **PCA y reducción dimensional: espectro frente a señal** — cap. 14 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/14-pca.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/14-pca.ipynb))
- **Selección de modelos: multiplicidad, validación e inferencia honesta** — cap. 15 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/15-seleccion-modelos.ipynb))
- **Cambio de distribución: covariate, label y concept shift** — cap. 16 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/16-shift.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/16-shift.ipynb))
- **Incertidumbre sobre rendimiento: intervalos, grupos y cobertura** — cap. 17 · 19 celdas · `numpy==2.5.5` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/17-incertidumbre.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/17-incertidumbre.ipynb))
- **Laboratorio integrador: de la selección estadística a una entrega auditable** — cap. 18 · 22 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `scikit-learn==1.10.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2018/18-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-18). Valida y ejecuta la serie con `python scripts/comprobar_f18.py --ejecutar`.

<a name="fasciculo-19"></a>

### Facsímil 19 · Aprendizaje probabilístico e inferencia bayesiana

- **Dos formas de modelar: generativos y discriminativos** — cap. 1 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/01-generativos-discriminativos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/01-generativos-discriminativos.ipynb))
- **Distribuciones conjuntas, marginales y condicionales** — cap. 2 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/02-conjuntas-condicionales.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/02-conjuntas-condicionales.ipynb))
- **Verosimilitud, MLE, identificabilidad e información de Fisher** — cap. 3 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/03-verosimilitud-fisher.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/03-verosimilitud-fisher.ipynb))
- **Familias exponenciales y estadísticos suficientes** — cap. 4 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/04-exponenciales-suficiencia.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/04-exponenciales-suficiencia.ipynb))
- **Prior, posterior y estimación MAP** — cap. 5 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/05-prior-map.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/05-prior-map.ipynb))
- **Conjugación y distribución predictiva posterior** — cap. 6 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/06-conjugacion-predictiva.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/06-conjugacion-predictiva.ipynb))
- **Regresión y clasificación bayesianas** — cap. 7 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/07-regresion-bayesiana.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/07-regresion-bayesiana.ipynb))
- **Modelos jerárquicos y partial pooling** — cap. 8 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/08-jerarquicos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/08-jerarquicos.ipynb))
- **Procesos gaussianos: funciones aleatorias y kernels** — cap. 9 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/09-procesos-gaussianos.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/09-procesos-gaussianos.ipynb))
- **Variables latentes y mezclas gaussianas** — cap. 10 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/10-latentes-gmm.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/10-latentes-gmm.ipynb))
- **EM: optimizar modelos de datos incompletos** — cap. 11 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/11-em.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/11-em.ipynb))
- **Redes bayesianas, campos de Markov y grafos de factores** — cap. 12 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/12-redes-factores.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/12-redes-factores.ipynb))
- **Inferencia exacta: eliminación de variables y junction trees** — cap. 13 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/13-eliminacion-exacta.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/13-eliminacion-exacta.ipynb))
- **Belief propagation: mensajes exactos y aproximados** — cap. 14 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/14-belief-propagation.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/14-belief-propagation.ipynb))
- **Modelos ocultos de Markov: forward-backward y Viterbi** — cap. 15 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/15-hmm.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/15-hmm.ipynb))
- **Modelos de espacio de estados, Kalman y partículas** — cap. 16 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/16-kalman-particulas.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/16-kalman-particulas.ipynb))
- **Monte Carlo, importancia y reducción de varianza** — cap. 17 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/17-monte-carlo.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/17-monte-carlo.ipynb))
- **MCMC: Metropolis y Gibbs** — cap. 18 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/18-mcmc.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/18-mcmc.ipynb))
- **HMC, NUTS y diagnóstico de convergencia** — cap. 19 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `pymc==6.5.1`, `arviz==1.4.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/19-hmc-nuts.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/19-hmc-nuts.ipynb))
- **Inferencia variacional y amortizada** — cap. 20 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/20-variacional.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/20-variacional.ipynb))
- **Programación probabilística, comprobaciones predictivas y SBC** — cap. 21 · 19 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `pymc==6.5.1`, `arviz==1.4.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/21-ppl-sbc.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/21-ppl-sbc.ipynb))
- **Laboratorio integrador: fiabilidad jerárquica de sistemas de IA** — cap. 22 · 22 celdas · `numpy==2.5.5`, `scipy==1.18.1`, `arviz==1.4.0` ([abrir en Colab](https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/Facs%C3%ADmil%2019/22-laboratorio-integrador.ipynb) · [descargar](https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/Facs%C3%ADmil%2019/22-laboratorio-integrador.ipynb))

Kit exacto y verificación SHA-256 en cada cuaderno. [Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-19). Valida y ejecuta la serie con `python scripts/comprobar_f19.py --ejecutar`.

<!-- /índice -->

## Qué lleva cada cuaderno

Los cuadernos de la edición 1.1 (F01–F12 y cuaderno cero) siguen esta plantilla:

1. **Portada:** qué vas a aprender, prerrequisitos, instrucciones y duración orientativa.
2. **Desarrollo:** texto y código alternados, experimentos con números y figuras.
3. **Pruébalo tú:** actividades para cambiar datos, con pista y espacio para escribir.
4. **Errores comunes** y **Qué te llevas**.
5. **Ficha:** web, autor, fecha y versión.

Las series autónomas desde F13 siguen una secuencia común: comprobar y preparar el ZIP, formular una
hipótesis, leer el código y contrato, ejecutar la evidencia, contrastarla y realizar sus pruebas.
El README incluido desarrolla la actividad, los retos, las referencias y los criterios de entrega.
Los integradores que separan validación y prueba congelan la elección antes de puntuar test;
un resultado rechazado por una puerta de calidad es también un aprendizaje.

El contenido incluye modelos sintéticos identificados, entrenamiento real de modelos pequeños,
series eléctricas EIA-930 y un caso de grafos basado en tres instantáneas de HF//RADAR.
Consulta el origen y alcance en cada contrato. No generalices sus métricas a producción ni
interpretes un diagnóstico de convergencia como certificado universal.

Las carpetas **Facsímil NN** se corresponden con los fascículos de la web. En F01–F12 un
cuaderno puede practicar varios capítulos: su portada y la tabla indican cuáles. En las
series autónomas hay un cuaderno por capítulo. No cambies nombres de archivos sin coordinar
enlaces web y manifiestos.

## Rutas de aprendizaje propuestas

No tienes que recorrer todos los fascículos para empezar. Elige un hilo y sigue los cuadernos
en orden dentro de cada fascículo; la tabla de capítulos enlaza la teoría necesaria.

- **De cero a modelos de IA:** F01 → F02 → F03 → F04; continúa con F13 para entrenamiento y adaptación.
- **Construir y medir sistemas:** F04 → F05 → F06 → F07 → F08 → F09; termina con F17 para tomar decisiones
  bajo restricciones y F18 para evaluar generalización.
- **Secuencias y percepción:** F03 → F11 → F14 → F15; experimenta con predicción temporal, vídeo, audio y modelos generativos.
- **Representaciones y conocimiento:** F02 → F12 → F16; sigue con F19 para modelos gráficos e inferencia probabilística.
- **Decisión bajo incertidumbre:** F07 → F10 → F17 → F18 → F19; distingue predicción, decisión,
  selección honesta, posterior y calidad de inferencia.

## Para quien enseña

- **[Guía docente de la edición 1.1](docs/GUIA-DOCENTE.md).** Respuestas verificadas de sus ejercicios,
  figuras, tropiezos habituales y propuestas de sesión.
- **[Guía docente de laboratorios autónomos](docs/GUIA-LABORATORIOS.md).** Pregunta, evidencia de
  referencia, requisitos y enlace al capítulo de cada práctica, generados desde el cuaderno y su kit.
  Usa el README interno para retos, controles y criterios de entrega.
- **[Capítulos y cuadernos](docs/CAPITULOS-Y-CUADERNOS.md).** Correspondencia completa de los capítulos,
  incluso los que no tienen un cuaderno específico; consulta los ZIP del libro para otras prácticas.

## Comprobar que todo sigue bien

Cada PR y cada push a main dispara GitHub Actions. Un job valida y ejecuta la edición 1.1 (34 cuadernos más el cero);
cada serie autónoma tiene un job con sus versiones fijadas y ejecución real de todas sus celdas.
Para comprobar la documentación y plantilla basta Python 3.12; instala `requirements-dev.txt`
para validar notebooks y ejecutar las comprobaciones. Usa un entorno independiente por serie
y las dependencias que declara su job en [.github/workflows/cuadernos.yml](.github/workflows/cuadernos.yml).

```bash
python scripts/comprobar.py                 # plantilla legada y documentación del catálogo completo
python scripts/comprobar.py --ejecutar      # ejecuta los 35 legados y verifica cifras de la guía 1.1
python scripts/comprobar.py --solo "Facsímil 07/02-coste-error-umbral.ipynb"
python scripts/comprobar_f19.py --ejecutar  # ejemplo: F19, en su entorno fijado
# Para otra serie, usa su comprobador enlazado debajo de su lista en el índice.
```

La comprobación de la edición 1.1 valida formato, plantilla, fecha y versión, pistas de los ejercicios,
número de líneas de código, tildes, enlaces, dependencias, imágenes y su guía. Con `--ejecutar`
comprueba también los resultados reales de los experimentos. Los comprobadores de las series autónomas
validan su manifiesto, el SHA-256 del ZIP, sus enlaces, las celdas y el contrato de ejecución.
Las tres piezas generadas del catálogo se verifican en ambos casos mediante el job principal.

## Para mantener y sincronizar el catálogo

**Edición 1.1:** edita el cuaderno sin salidas, actualiza las respuestas de su guía y pistas si cambian
los experimentos, y regenera su imagen con `python scripts/generar_imagenes.py --solo <cuaderno>`
si cambia la portada o sus figuras. El generador de imágenes requiere nbconvert y Chromium/Chrome.
Comprueba con `python scripts/comprobar.py --ejecutar`.

**Series autónomas:** el ZIP y el cuaderno se sincronizan desde el capítulo/kit fuente del libro.
No edites a mano el Base64 del kit ni los SHA-256 del manifiesto. Para añadir un fascículo nuevo,
conserva una portada con su número, título y capítulo, enlace canónico a la web, ZIP exacto con
`requirements.txt`, y el comprobador/manifiesto/job de CI de esa serie. El catálogo los descubre
sin escribir listas duplicadas, y rechaza series incompletas o un manifiesto que no cubra sus cuadernos.
Si el título editorial del capítulo difiere del cuaderno, usa
`scripts/ajustes-titulos-autonomos.json` solo para esa excepción comprobada.

Regenera las tres piezas a partir de los archivos reales:

```bash
python scripts/generar_readme.py
python scripts/generar_tabla.py
python scripts/generar_guia_laboratorios.py
python scripts/comprobar.py
```

Los modos `--check` comprueban que no quede documentación obsoleta. La guía y las imágenes de
la edición 1.1 conservan sus propios controles. Las series autónomas verifican la integridad del
ZIP y de su cuaderno, su enlace y ejecución, y no heredan la plantilla ni las fechas de la edición 1.1.
