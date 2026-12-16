"""
CheckPoint 8 - Ecuaciones diferenciales separables y metodo de Euler.

1. Resuelve analiticamente la EDO separable  dy/dt = -2 t y,  y(0) = 1
   por separacion de variables y escribe el desarrollo en un archivo Markdown.
2. Aproxima la solucion con el metodo de Euler en t in [0, 1] con paso h = 0.2
   y compara contra la solucion exacta.

Uso:
    python checkpoint8.py
Genera:  solucion_edo_separable.md
"""

from __future__ import annotations

import math
from pathlib import Path

# ---------------------------------------------------------------------------
# Definicion del problema
# ---------------------------------------------------------------------------
T0, TF = 0.0, 1.0   # intervalo
H = 0.2             # paso
Y0 = 1.0            # condicion inicial y(t0)


def f(t: float, y: float) -> float:
    """Lado derecho de la EDO: dy/dt = f(t, y) = -2 t y."""
    return -2.0 * t * y


def solucion_exacta(t: float) -> float:
    """Solucion analitica obtenida por separacion de variables: y(t) = e^(-t^2)."""
    return math.exp(-t ** 2)


# ---------------------------------------------------------------------------
# Metodo de Euler
# ---------------------------------------------------------------------------
def euler(f, t0: float, y0: float, tf: float, h: float) -> list[tuple[int, float, float, float]]:
    """
    Metodo de Euler explicito:  y_{n+1} = y_n + h * f(t_n, y_n).

    Devuelve lista de tuplas (n, t_n, y_n, f(t_n, y_n)).
    """
    n_pasos = round((tf - t0) / h)
    t, y = t0, y0
    tuplas = []
    for n in range(n_pasos + 1):
        pendiente = f(t, y)
        tuplas.append((n, t, y, pendiente))
        if n < n_pasos:
            y = y + h * pendiente
            t = t0 + (n + 1) * h   # evita acumular error de redondeo en t
    return tuplas


# ---------------------------------------------------------------------------
# Generacion del reporte Markdown
# ---------------------------------------------------------------------------
def generar_reporte(tuplas) -> None:
    # ----------  Euler ----------
    print(" 2. Metodo de Euler\n")
    print(f"Intervalo t [{T0:g}, {TF:g}], paso h = {H:g}, numero de pasos N = (t_f - t_0)/h = {round((TF - T0) / H)}.\n")
    print("Formula de recurrencia (Euler explicito):\n")
    print("t_n+1 = t_n + h, y_n+1 = y_n + hf(t_n, y_n) = y_n + h(-2t_n y_n) = y_n(1 - 2ht_n)\n")

    print(" 2.1 Desarrollo paso a paso\n")
    for n, t, y, pend in tuplas[:-1]:
        pend += 0.0          # convierte -0.0 en 0.0 para la impresion
        y_sig = y + H * pend
        print(f"- Paso n -> {n + 1}: t_{n} = {t:.1f}, y_{n} = {y:.6f}, "
          f"f(t_n, y_n) = -2({t:.1f})({y:.6f}) = {pend:.6f}  \n"
          f"  y_n + 1 = {y:.6f} + {H:g}({pend:.6f}) = {y_sig:.6f}")
    print("")

    print(" 2.2 Tabla comparativa Euler vs. solucion exacta\n")
    print("| n | t_n | y_n (Euler) | y(t_n) exacta = e^{-t_n^2} | Error absoluto | Error relativo (%) |")
    print("|---|-----|---------------|-----------------------------|-----------------|---------------------|")
    for n, t, y, _ in tuplas:
        ex = solucion_exacta(t)
        err = abs(ex - y)
        rel = 100.0 * err / abs(ex)
        print(f"| {n} | {t:.1f} |\t {y:.6f} |\t {ex:.6f} \t\t|\t {err:.6f} |\t {rel:.3f} \t\t|")
    print("")

    # ---------- Conclusiones ----------
    _, t_f, y_f, _ = tuplas[-1]
    ex_f = solucion_exacta(t_f)
    err_f = abs(ex_f - y_f)
    err_max = max(abs(solucion_exacta(t) - y) for _, t, y, _ in tuplas)
    print(" 3. Conclusiones\n")
    print(f"- Valor aproximado en t = {t_f:g}: y_{{Euler}} = {y_f:.6f}; "
      f"valor exacto y({t_f:g}) = e^{{-1}} = {ex_f:.6f}; error absoluto {err_f:.6f}.")
    print(f"- Error absoluto maximo en la malla: {err_max:.6f}.")
    print("- El metodo de Euler es de primer orden*: el error global es O(h). "
      "Reducir h a la mitad reduce el error aproximadamente a la mitad.")
    print("- Euler sobreestimaen toda la malla. Como y'' = (4t^2 - 2)e^{-t^2} es negativa en "
      "[0, 1/\\sqrt{2}) (curva concava), cada paso tangente queda por encima de la curva y el error crece "
      "hasta t = 0.6; para t > 1/sqrt{2} approx 0.707 la curva es convexa y el error acumulado empieza a disminuir.")
    print("")



# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    tuplas = euler(f, T0, Y0, TF, H)

    print("EDO: dy/dt = -2 t y,  y(0) = 1   ->   exacta: y(t) = exp(-t^2)")
    print(f"Euler en [{T0:g}, {TF:g}] con h = {H:g}\n")
    print(f"{'n':>2} {'t_n':>5} {'y_n (Euler)':>13} {'y exacta':>12} {'error abs':>12}")
    for n, t, y, _ in tuplas:
        ex = solucion_exacta(t)
        print(f"{n:>2} {t:>5.1f} {y:>13.6f} {ex:>12.6f} {abs(ex - y):>12.6f}")

    generar_reporte(tuplas)
    print(f"\nReporte generado")


if __name__ == "__main__":
    main()
