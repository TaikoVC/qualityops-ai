"""Gráficas del informe técnico de calidad (T35), generadas desde los JSON reales del programa.

Uso:  python graficas.py <carpeta_reports> <carpeta_salida>
Lee metrics.json (python -m qualityops) y produce PNG a 200 dpi. Paleta: azul de serie única y
colores de estado (aprobado/omitido/fallido) siempre con etiqueta de texto, nunca color solo.
"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

AZUL = "#257de0"
TEXTO, TEXTO2, REJILLA = "#191919", "#666666", "#e6e6e6"
BUENO, AVISO, CRITICO = "#0aac23", "#fbb315", "#dc3c3d"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": REJILLA,
                     "axes.labelcolor": TEXTO2, "xtick.color": TEXTO2, "ytick.color": TEXTO2,
                     "text.color": TEXTO})


def _limpiar(ax):
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.tick_params(length=0)


def cobertura_por_archivo(m, salida):
    filas = sorted(m["producto"]["cobertura"]["por_archivo"], key=lambda f: f["pct"])
    umbral = 75.0
    fig, ax = plt.subplots(figsize=(7.2, 0.26 * len(filas) + 0.9))
    nombres = [f["archivo"].replace("qualityops/", "") for f in filas]
    valores = [f["pct"] for f in filas]
    ax.barh(nombres, valores, color=AZUL, height=0.62)
    ax.axvline(umbral, color=TEXTO2, lw=1, ls="--")
    ax.text(umbral + 0.8, len(filas) - 0.4, f"umbral {umbral:.0f} %", color=TEXTO2, fontsize=8)
    for i, v in enumerate(valores):
        ax.text(v + 0.8, i, f"{v:.1f}", va="center", fontsize=7.5, color=TEXTO)
    ax.set_xlim(0, 108)
    ax.xaxis.grid(True, color=REJILLA, lw=0.6)
    ax.set_axisbelow(True)
    _limpiar(ax)
    ax.set_xlabel("Cobertura de líneas (%)")
    ax.set_title(f"Cobertura por archivo — global {m['producto']['cobertura']['global_pct']} %",
                 loc="left", fontsize=10, color=TEXTO)
    fig.tight_layout()
    fig.savefig(salida / "G1_cobertura_por_archivo.png", dpi=200)
    plt.close(fig)


def resultados_pruebas(p, salida, titulo, nombre):
    """p = {'aprobadas': n, 'fallidas': n, 'omitidas': n} -> barra horizontal segmentada."""
    partes = [("Aprobadas", p["aprobadas"], BUENO), ("Omitidas (bloqueadas)", p["omitidas"], AVISO),
              ("Fallidas", p["fallidas"], CRITICO)]
    total = sum(v for _, v, _ in partes)
    fig, ax = plt.subplots(figsize=(7.2, 1.45))
    x = 0
    for etiqueta, v, color in partes:
        if v:
            ax.barh([0], [v], left=x, color=color, height=0.5, edgecolor="white", linewidth=2)
            ax.text(x + v / 2, -0.48, f"{etiqueta}\n{v} ({100 * v / total:.1f} %)", ha="center", va="top",
                    fontsize=8, color=TEXTO)
        x += v
    ax.set_xlim(0, total)
    ax.set_ylim(-1.2, 0.5)
    ax.axis("off")
    ax.set_title(f"{titulo} — {total} pruebas", loc="left", fontsize=10, color=TEXTO)
    fig.tight_layout()
    fig.savefig(salida / nombre, dpi=200)
    plt.close(fig)


def complejidad(m, salida):
    funcs = sorted(m["producto"]["complejidad"]["funciones"], key=lambda f: -f["cc"])[:12][::-1]
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    nombres = [f"{f['nombre']} ({Path(f['archivo']).stem})" for f in funcs]
    ax.barh(nombres, [f["cc"] for f in funcs], color=AZUL, height=0.62)
    ax.axvline(10, color=TEXTO2, lw=1, ls="--")
    ax.text(10.1, len(funcs) - 0.6, "máximo permitido 10", color=TEXTO2, fontsize=8)
    for i, f in enumerate(funcs):
        ax.text(f["cc"] + 0.15, i, str(f["cc"]), va="center", fontsize=7.5)
    ax.set_xlim(0, 13)
    ax.xaxis.grid(True, color=REJILLA, lw=0.6)
    ax.set_axisbelow(True)
    _limpiar(ax)
    ax.set_xlabel("Complejidad ciclomática (McCabe)")
    ax.set_title("Las 12 funciones más complejas", loc="left", fontsize=10)
    fig.tight_layout()
    fig.savefig(salida / "G3_complejidad.png", dpi=200)
    plt.close(fig)


def defectos(m, salida):
    defs = m["defectos"]["defectos"]
    fases = ["revision", "pruebas", "produccion"]
    etiquetas = {"revision": "Revisión", "pruebas": "Pruebas", "produccion": "Producción"}
    conteo = [sum(d["fase"] == f for d in defs) for f in fases]
    fig, ax = plt.subplots(figsize=(7.2, 1.9))
    ax.barh([etiquetas[f] for f in fases][::-1], conteo[::-1], color=AZUL, height=0.55)
    for i, v in enumerate(conteo[::-1]):
        ax.text(v + 0.05, i, str(v), va="center", fontsize=8)
    ax.set_xlim(0, max(conteo) + 1)
    _limpiar(ax)
    ax.xaxis.set_visible(False)
    ax.set_title(f"Defectos por fase de detección (n = {len(defs)})", loc="left", fontsize=10)
    fig.tight_layout()
    fig.savefig(salida / "G4_defectos_por_fase.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    rep, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    m = json.loads((rep / "metrics.json").read_text(encoding="utf-8"))
    cobertura_por_archivo(m, out)
    pr = m["pruebas"]
    resultados_pruebas({"aprobadas": pr["aprobadas"], "fallidas": pr["fallidas"] + pr["errores"],
                        "omitidas": pr["omitidas"]}, out, "Suite automatizada (ejecución del motor)",
                       "G2_resultados_suite.png")
    complejidad(m, out)
    defectos(m, out)
    print("ok", sorted(p.name for p in out.glob("*.png")))
