# Terminal Heatmap Viewer

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Terminal](https://img.shields.io/badge/Terminal-CLI-black.svg)]()

Turn any numeric matrix into a shaded terminal heatmap — darker blocks mean higher values, so patterns jump out instantly.

## Features

- Shaded heatmap using ░▒▓█ intensity blocks
- Row labels and a low-to-high legend
- Enter any matrix row by row
- Built-in `--demo` mode with sample data

## How to Run

```bash
python3 terminal_heatmap_viewer.py
```

Run the built-in demo (no input needed):

```bash
python3 terminal_heatmap_viewer.py --demo
```

Requires Python 3.8+ and only the standard library — no extra packages to install.

## Example Output

```
Mon       12 ▒▒  45 ██  78 ░░  33
Tue      ██  90 ░░  22 ▒▒  61 ██  84
Wed      ░░  35 ▓▓  70 ░░  15 ▒▒  50
Thu      ▓▓  66 ▒▒  48 ██  92 ░░  27

Low 12 ░▒▓█ High 92   (shade = value)
```

## Author

**Shabd Vyas** — Junior AI Engineer
