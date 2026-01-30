# ASCII Art Generator (Manual, Windows)

## Project Purpose
- Generate ASCII art purely with for loops and if/elif/else.
- Reproduce a specific layout by controlling exact character positions per row.
- Serve as a hands-on reference for manual ASCII composition without third‑party libraries.

## Files Overview
- Project.py
  - Manual, row‑by‑row ASCII rendering.
  - Uses only standard Python print/loops and per‑column condition checks.
- Calm.png
  - Sample image asset included in the project directory (not used by Project.py).
- README.md
  - This documentation file.

## How It Works
- Fixed row layout
  - Each row is printed by iterating columns (e.g., range(101)).
  - Character at a column is selected via if/elif rules (e.g., print("%") at specific indices).
  - A newline is printed after the row finishes, forming the final artwork.
- Character selection
  - Common symbols used: @ % # * + - = and others.
  - Positions are hardcoded per row to match a target screenshot or pattern.

## Run Instructions
- Prerequisites
  - Python 3.8+ installed.
- Run

  ```bash
  python "path_to_project\Project.py"
  ```

## Customization
- Adjust width
  - Change the range size in for i in range(…): to widen or narrow rows.
- Edit shapes
  - Update index checks (i == N or i in [...]) to place symbols differently.
- Add rows
  - Copy an existing row block and modify its conditions to extend the artwork.

## Tips
- Use a monospaced font
  - View in a terminal/editor with a monospaced font to keep alignment.
- Windows paths
  - Quote paths or use raw strings when referencing files.

## Troubleshooting
- Misaligned art
  - Ensure your viewer uses a monospaced font and no line wrapping.
- Unexpected characters
  - Confirm your terminal encoding supports the symbols you print.

