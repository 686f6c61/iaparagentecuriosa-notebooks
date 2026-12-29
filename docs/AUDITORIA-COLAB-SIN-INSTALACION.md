# Colab CPU sin instalaciones: auditoría de compatibilidad y comprensión visual

29/12/2026 · Cuaderno cero y 175 cuadernos de los 20 fascículos.

## Qué significa «Ejecutar todas»

Se abre el cuaderno y se ejecutan las celdas, sin instalar paquetes, crear otro intérprete o reiniciar el kernel. No se piden claves de API ni GPU. La ruta usa el Python y las bibliotecas que Google Colab ya incluye. Los kits autónomos mantienen el ZIP original (SHA-256), pruebas, contratos, referencias y versiones históricas; la copia extraída es una zona de trabajo aislada de archivos, no un entorno Python nuevo. Las cifras de una sesión con bibliotecas diferentes son resultados nuevos y pueden variar. El cuaderno lo indica, no sustituye silenciosamente las cifras de referencia ni cambia umbrales para obtener un resultado favorable.

Google Colab actualiza su imagen; no se promete compatibilidad indefinida con cualquier runtime antiguo o futuro. La [documentación oficial de versiones](https://research.google.com/colaboratory/runtime-version-faq.html) explica que muchas bibliotecas están preinstaladas. El [inventario oficial del backend, commit 04889d6](https://github.com/googlecolab/backend-info/blob/04889d6f9d4c31b82fac63c95fb4133bd2f2c3f3/pip-freeze.txt) advierte que su lista puede no corresponder al contenedor de producción. Por eso se comprobó también una sesión real recién asignada de Google Compute Engine CPU el 29/12/2026 a las 18:22 CET (Python 3.13.18, GCC 13.3.0). Coincidían las bibliotecas relevantes:

| Biblioteca | Colab CPU observado | Versiones de referencia utilizadas en los ZIP |
| --- | --- | --- |
| NumPy | 2.4.6 | 2.5.5 |
| SciPy | 1.16.3 | 1.18.1 |
| scikit-learn | 1.6.1 | 1.10.0 |
| PyTorch | 2.14.1+cpu | 2.16.0 (CPU) |
| Pandas | 2.2.3 | 3.1.2 en entorno de validación F14 |
| Matplotlib | 3.10.0 | 3.11.2 |
| NetworkX | 3.7 | 3.7 |
| Statsmodels | 0.15.0 | 0.15.0 |
| PyMC | 5.28.5 | 6.5.1 |
| ArviZ | 0.22.0 | 1.4.0 |
| safetensors | 0.8.0 | 0.8.0 |
| Transformers | 5.24.1 | 5.27.1 |
| Hugging Face Hub | 1.33.0 (inventario oficial) | 2.8.0 |
| tiktoken | 0.14.0 | 0.14.0 |
| Pydantic | 2.14.4 | 2.14.4 |
| OR-Tools | no disponible | 9.15.6755 |
| Chronos Forecasting | no disponible | 3.0.0 |

El archivo [`requirements-colab-cpu.txt`](../requirements-colab-cpu.txt) prepara un runner de pruebas, no es un comando que el alumno deba ejecutar en Colab. Las versiones del controlador Jupyter local/CI pueden diferir del servicio alojado. Las mediciones exhaustivas de abajo son kernels Jupyter reales en macOS CPU con los perfiles científicos declarados; no son 176 sesiones independientes del servicio alojado de Google. La comprobación de entorno y las pruebas efectivas detectan futuras incompatibilidades en vez de instalar paquetes silenciosamente.

## Los casos donde compatibilidad no significa repetir las mismas cifras

- **F13.08, congelación y publicación del candidato.** El verificador original incluye en su recibo PyTorch 2.16.0 y safetensors 0.8.0. En Colab con PyTorch 2.14.1 no se elude esa condición: se verifica el recibo y se provoca el rechazo auténtico `dependency version mismatch`, con el lector de ejemplos reservados bloqueado. Se ejecuta una inferencia nueva sobre cuatro tokens sintéticos, cuatro controles originales de integridad sin reserva y el contraste de adulteración de archivos. La protección de la práctica tampoco lee los bytes reservados para calcular huellas: comprueba metadatos de archivo y no los copia. Se muestra el informe histórico de prueba, sin cambiarlo ni atribuirlo a la sesión. En entorno fijado, se ejecutan el evaluador y la suite completos. No se reelige candidato, reabre reserva ni cambia permiso de publicación.
- **F17.08, programación por restricciones.** Si OR-Tools existe, se utiliza el CP-SAT del ZIP. Si falta, se muestra su código original, se enumeran aquí todas las asignaciones enteras de inicio del pequeño contrato con Python estándar y se verifica cada calendario por duración, precedencia y exclusión. Óptimo 9 y horizonte 4 infactible, con las pruebas originales. No es CP-SAT ni implementa su propagación, relajaciones o aprendizaje de cláusulas. El horizonte editable vuelve a mostrar el dominio y número de soluciones: es una explicación de la búsqueda y el certificado, no un benchmark de velocidad de OR-Tools.
- **F14.08/11/12, Chronos.** La ruta base verifica y usa predicciones archivadas de la ejecución real de referencia. La inferencia con los pesos originales se conserva como alternativa fuera de Ejecutar todas, en un entorno ya preparado. No se afirma que se recalculó Chronos sin su biblioteca ni sus pesos.
- **F19.19/21, NUTS.** Se ejecuta realmente PyMC 5 en el perfil nativo observado. El linker Python de PyTensor evita compilar C en el runtime; ArviZ 0 devuelve Dataset donde ArviZ 1 devuelve directamente valores. La copia temporal adapta únicamente la extracción del diagnóstico. Continúan el modelo, cadenas, semillas, controles y umbrales; cero divergencias y R-hat/ESS no certifican convergencia. F19.22 también mide diagnósticos Gibbs con ArviZ del entorno.
- **F04.01, tokenizer.** `cl100k_base` necesita las reglas de vocabulario oficiales. Si no existen en caché, tiktoken descarga ese pequeño recurso público sin API. No es una instalación de paquetes. En las pruebas offline se prepara antes y se comprueba su tamaño de vocabulario, sin descargar pesos de modelos.

No se reduce un objetivo científico para ocultar un fallo de instalación. Se conserva el programa original para quien necesite repetir el contrato fijado, y se diferencia cada variación nativa.

## Figuras para aprender tocando

Las figuras experimentales del kit, su procedencia y las nuevas figuras se pueden visualizar directamente al ejecutar, sin CDN ni Mermaid crudo. F14–F16 ya no limitan las imágenes de salida a tres. Cada imagen muestra si su huella coincide con la original incluida (archivada o reproducción exacta) o es nueva de la sesión. Se incorporan **356 SVG únicos** de los capítulos correspondientes, evitando reincluir una lámina idéntica a las que el kit ya muestra. Las láminas se verifican por SHA-256, no son mediciones nuevas; se muestran al terminar la ejecución, para que no adelanten decisiones del integrador. El catálogo incluye **12 nuevos talleres visuales calculados**, entre ellos:

- matriz de primer error de validación Pydantic; auditoría de estados de herramientas; traza temporal de un agente simulado con presupuesto editable;
- histograma de correlaciones espurias y comparación de CV con/sin fuga; matrices de confusión por slice, conteos y denominador de clase; densidad de ruido Laplace con épsilon editable; matriz de guardas de un banco sintético de inyecciones;
- horizonte de calendario y búsqueda exhaustiva, riesgo acumulado de inspeccionar clasificadores moneda y predictiva beta-binomial;
- franja de ranking y presupuesto de F20.24 con un lote sintético independiente del test: cambiar cupo .6→.8 cambia selección 3→4 y utilidad .75→.77 en el mismo kernel. No se cambia recibo ni se utiliza la reserva.

F08.05 corregía un error de denominador: falso positivo = FP/(FP+TN), falso negativo = FN/(FN+TP), no FP/n del grupo. En el caso de referencia, A 510 casos: 24/236 (10,2%) y 19/274 (6,9%); B 90 casos: 23/34 (67,6%) y 35/56 (62,5%). La guía y la figura reproducen el cálculo. Si no existe clase verdadera, tasa no definida (NaN), nunca cero artificial. Los pesos sobre el test antiguo son diagnóstico ilustrativo, no selección de política definitiva.

Las 356 láminas SVG se renderizaron con librsvg a 360 px, sin imágenes vacías ni referencias externas, con hojas de contacto. Se capturaron las visualizaciones de los ocho cuadernos sin figura anteriores desde sus salidas de kernel real. No se contaron como figuras logos, celdas Markdown ni capturas inventadas. La galería de README conserva sus 352 WebP históricos; cada tarjeta sigue siendo selección de evidencia de referencia, no un inventario de todo el recorrido visual.

## Cómo se prueba que no instala nada

1. Cada cuaderno se ejecuta en un kernel real nuevo, HOME/directorio temporal y sin credenciales heredadas. Se bloquean `pip`, `uv`, `apt`, `conda`, `brew` y otros gestores, `venv`/`ensurepip` tanto mediante audit hook como PATH trampa. Se registra cada intento incluso si el código lo captura con try/except. Una prueba negativa demuestra que un subprocess que intenta llamar al gestor o crear un venv queda bloqueado y registrado. No se intenta instalar realmente ningún paquete con esa fixture.
2. Se compara el inventario de distribuciones del kernel antes y después y las listas externas de paquetes. En la prueba local, el sandbox de macOS deniega conexiones IP salientes, también en procesos hijos (comprobado haciendo que un hijo intente conectar a una dirección de documentación). CI prepara las dependencias y el recurso del tokenizer **antes**; ejecuta la matriz nativa en un namespace Linux con solo loopback y desciende a usuario no privilegiado antes de iniciar el kernel. El hijo de prueba debe recibir error de red inaccesible; si el namespace no se puede crear el job falla, no cambia a una ejecución online.
3. Se mantiene la matriz histórica de Python 3.12 y 3.13 con dependencias fijadas, y se añade otra matriz para el perfil científico real de Colab CPU 3.13 sin OR-Tools ni Chronos. Los kits pasan pruebas propias, el cuaderno ejecuta una práctica, muestra resultados y figura(s). Se rechazan celdas con instalaciones o venv mediante comprobación estática. Esta guardia de pruebas no es una frontera de seguridad para código arbitrario.

La auditoría anterior sigue disponible como registro histórico; su bootstrap aislado ya no describe la ruta actual.

## Resultados de ejecución completos

Cada cifra de esta tabla procede de cuadernos cuyos SHA coinciden con la edición que se publica. No incluye las dos celdas que añade la fixture de guardia ni repeticiones del desarrollo. El detalle individual, tiempos y huellas están en el [JSON auditable](auditoria-colab-cpu-2026-12-29.json).

| Perfil | Cuadernos | Celdas ejecutadas | Figuras visibles | Sin figura | Intentos de instalación |
| --- | ---: | ---: | ---: | ---: | ---: |
| Python 3.12 | 176/176 | 2250 | 701 | 0 | 0 |
| Python 3.13 | 176/176 | 2250 | 701 | 0 | 0 |

Ambos perfiles terminaron Run All sin errores y con el inventario de paquetes idéntico. No se ocultaron los avisos de bibliotecas; se registran por categoría en el JSON. Las 141 huellas ZIP, las 352 imágenes WebP y los 175 espejos web se comprobaron sin alteración de fuentes. La matriz GitHub Actions de Linux y los canaries adicionales en el servicio alojado deberán confirmarse en la revisión de publicación; esta evidencia no los suplanta.
