# momento

A lightweight, minimalist Python year-view calendar GUI inspired by classic terminal `cal` layouts. Zero external dependencies — built purely with Python's built-in `tkinter`.

## Features
- **Full Year View:** Clean 12-month monospace layout with instant year switching (`<`, `>`, or direct year input).
- **3-Color Event Underlines:**
  - **Red:** Major national & lunar holidays (Tet, Reunification Day, National Day, etc.).
  - **Yellow:** Minor observances & international days (Earth Day, Women's Day, Teachers' Day, etc.).
  - **Light Blue:** Personal custom notes (supports multi-color split underlines when events overlap).
- **Hover Tooltips & Side Note Panel:** Hover over any date for details; click a date to add or remove personal notes.
- **Light & Dark Mode:** One-click theme toggle.

## Quick Start
Requires Python 3.8+ (no `pip install` needed):
```bash
python momento.py