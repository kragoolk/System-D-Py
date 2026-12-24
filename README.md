# System-D-Py

A menu-driven system diagnostics tool for the terminal, written in Python with a retro sci-fi look. Built with AI assistance.

(No relation to Linux systemd.)

## What it shows

- System and OS details
- CPU use per core
- RAM and swap use
- Disk space per drive
- Network interfaces and traffic totals
- Top 10 processes by CPU, with thread counts

## Run it

Needs Python 3.

```bash
git clone https://github.com/kragoolk/System-D-Py.git
cd System-D-Py
pip install -r requirements.txt
python system_diagnostics.py
```

If `psutil` or `rich` is missing, the script installs it with pip when it starts. Use a virtual environment if you don't want that on your main Python setup.

Pick a number from the menu, or `7` to see everything at once.
