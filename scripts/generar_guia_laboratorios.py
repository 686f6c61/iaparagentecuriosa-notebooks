#!/usr/bin/env python3
"""Genera la guía de las series autónomas desde sus portadas y evidencia, sin ejecutar código."""
import sys
from pathlib import Path
from urllib.parse import quote

import generar_readme

GUIA = generar_readme.RAIZ / "docs" / "GUIA-LABORATORIOS.md"
INI = "<!-- Generado por scripts/generar_guia_laboratorios.py; no editar a mano -->"


def guia():
    todos, biblioteca = generar_readme.inventario()
    cuadernos = [d for d in todos if d["autonomo"]]
    out = [INI, "", "# Guía docente de laboratorios autónomos", "",
           f"Esta guía cubre los {len(cuadernos)} cuadernos de las series autónomas. "
           "La [guía de la edición 1.1](GUIA-DOCENTE.md) conserva las respuestas desarrolladas "
           "de los ejercicios originales (incluido el cuaderno cero).", "",
           "Cada ficha recoge literalmente la pregunta y la evidencia que el cuaderno propone "
           "contrastar. El ZIP incorporado, identificado por SHA-256, es la fuente del código, los "
           "datos, las pruebas, el README de la práctica y sus referencias. No se inventan "
           "soluciones ni un tiempo estimado de ejecución para los capítulos nuevos.", "",
           "## Cómo preparar una sesión", "",
           "1. Lee el capítulo enlazado y la pregunta; pide una hipótesis antes de abrir la evidencia.",
           "2. Pulsa Ejecutar todas en Google Colab CPU. Usa bibliotecas preinstaladas sin instalar paquetes, "
           "crear venv ni reiniciar; conserva las cifras de referencia y las nuevas por separado. Lee los casos F13.08, F14.08/11/12 y F17.08 en la auditoría de compatibilidad. Si usas Jupyter local, prepara antes el entorno fijado.",
           "3. Comprueba los invariantes y controles negativos. Cambia en una copia un único supuesto "
           "del contrato, y escribe qué predices que ocurrirá y qué observaste.",
           "4. Pide una entrega con hipótesis, código/contrato, evidencia, comparación, denominadores, "
           "limitaciones y conclusión. No premies solo una cifra más alta; también se aprende de "
           "rechazos, incertidumbre o modelos que fallan la puerta de calidad.",
           "5. En cuadernos con fases validate y score, detén la sesión después de validación: "
           "conserva el recibo antes de abrir la prueba. No selecciones método o cambies criterios "
           "a partir de la prueba reservada.", "",
           "Los resultados dependen del contrato y de la precisión/entorno numérico. Los datos "
           "sintéticos no acreditan precisión ni SLA de sistemas reales; los casos reales archivados "
           "de series temporales y grafos deben interpretarse según su procedencia y corte. Los "
           "experimentos no requieren API ni GPU; F14 permite reproducir inferencia Chronos con "
           "descarga de pesos públicos fijados, aparte de la verificación offline.", ""]
    for f, v in biblioteca.items():
        ds = [d for d in cuadernos if d["facsimil"] == f]
        if not ds:
            continue
        numero = f[-2:]
        out += [f'<a name="facsimil-{numero}"></a>', "", f"## {f} · {v['nombre']}", ""]
        for d in ds:
            rel = quote(d["ruta"], safe="/")
            cap = d["capitulo"]
            dependencia = ", ".join(f"`{r}`" for r in d["paquetes"]) or "biblioteca estándar"
            out += [f"### C{cap:02d} · {d['titulo']}", "",
                    f"[Capítulo](https://iaparagentecuriosa.com/fasciculo-{numero}/#capitulo-{cap:02d}) · "
                    f"[Cuaderno](../{rel}) · [Colab]({generar_readme.enlace_colab(d['ruta'])}) · "
                    f"{d['celdas']} celdas", "",
                    f"**Pregunta.** {d['pregunta']}", "",
                    f"**Evidencia que debes contrastar.** {d['evidencia']}", "",
                    f"**Entorno del kit.** {dependencia}.", "",
                    ("**Evaluación por fases.** Validación, congelación del recibo y prueba posterior."
                     if d["fases"] else "**Comprobación.** Ejecuta el kit y sus pruebas, y revisa sus límites y variantes."), ""]
    return "\n".join(out).rstrip() + "\n"


def problemas():
    try:
        if GUIA.read_text(encoding="utf-8") != guia():
            return ["guía autónoma desactualizada: ejecuta python scripts/generar_guia_laboratorios.py"]
    except (ValueError, OSError) as exc:
        return [f"no se pudo generar la guía autónoma: {exc}"]
    return []


def main():
    esperado = guia()
    if "--check" in sys.argv:
        if GUIA.read_text(encoding="utf-8") != esperado:
            raise SystemExit("Guía de laboratorios desactualizada: ejecuta python scripts/generar_guia_laboratorios.py")
        print("Guía de laboratorios al día.")
    else:
        GUIA.write_text(esperado, encoding="utf-8")
        print("Guía de laboratorios regenerada.")


if __name__ == "__main__":
    main()
