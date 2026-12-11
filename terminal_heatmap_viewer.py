#!/usr/bin/env python3
"""Render a numeric matrix as a terminal heatmap. Stdlib only."""
import sys

SHADES = " ░▒▓█"

def heatmap(matrix, labels=None):
    """matrix: list of rows of numbers. Returns a shaded heatmap string."""
    if not matrix or not matrix[0]:
        return "Empty matrix."
    flat = [v for row in matrix for v in row]
    lo, hi = min(flat), max(flat)
    span = (hi - lo) or 1.0
    lines = []
    for r, row in enumerate(matrix):
        cells = []
        for v in row:
            level = min(int((v - lo) / span * 4), 4)
            cells.append(f"{SHADES[level] * 2}{v:>4g}")
        prefix = f"{labels[r]:<8} " if labels else ""
        lines.append(prefix + " ".join(cells))
    lines.append(f"\nLow {lo:g} {'░▒▓█'.join('')} High {hi:g}   (shade = value)")
    return "\n".join(lines)

DEMO = [
    [12, 45, 78, 33],
    [90, 22, 61, 84],
    [35, 70, 15, 50],
    [66, 48, 92, 27],
]

def main():
    if "--demo" in sys.argv:
        print("Terminal Heatmap — Sample Matrix")
        print(heatmap(DEMO, labels=["Mon", "Tue", "Wed", "Thu"]))
        return
    print("Terminal Heatmap Viewer")
    print("Enter one row per line, numbers separated by spaces. Blank line to finish.")
    matrix, labels = [], []
    i = 1
    while True:
        raw = input(f"Row {i}: ").strip()
        if not raw:
            break
        try:
            matrix.append([float(x) for x in raw.split()])
        except ValueError:
            print("Error: numbers only."); continue
        labels.append(f"Row {i}")
        i += 1
    if not matrix:
        print(heatmap(DEMO, labels=["Mon", "Tue", "Wed", "Thu"])); return
    print(heatmap(matrix, labels=labels))

if __name__ == "__main__":
    main()
