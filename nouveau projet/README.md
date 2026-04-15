#  Python Virtual Environments

A complete guide to creating, managing, and using Python virtual environments.

---

## What is a Virtual Environment?

A **virtual environment** is an isolated Python workspace that has its own interpreter, libraries, and scripts. It lets you manage dependencies per project without affecting your system-wide Python installation or other projects.

> Think of it as a separate "bubble" for each project — what happens inside stays inside.

---

## Why Use One?

- **Avoid dependency conflicts** — Project A needs `requests==2.28`, Project B needs `requests==2.31`? No problem.
- **Keep your system Python clean** — No polluting global packages.
- **Reproducible environments** — Share a `requirements.txt` so teammates get the exact same setup.
- **Easier debugging** — Minimal, controlled environments are easier to reason about.

---

## Creating a Virtual Environment

Python 3.3+ ships with `venv` built in.

```bash
# Create a virtual environment named "venv" in the current directory
python -m venv venv
```

You can name it anything, but `venv` and `.venv` are common conventions.

```bash
# Using a specific Python version
python3.11 -m venv venv
```

---

## Activating the Environment

You must **activate** the environment before using it.

| Platform | Command |
|----------|---------|
| **macOS / Linux** | `source venv/bin/activate` |
| **Windows (CMD)** | `venv\Scripts\activate.bat` |
| **Windows (PowerShell)** | `venv\Scripts\Activate.ps1` |
| **Git Bash (Windows)** | `source venv/Scripts/activate` |

Once activated, your terminal prompt will show the environment name:

```bash
(venv) user@machine:~/myproject$
```

---

## Deactivating the Environment

```bash
deactivate
```

This returns you to your system Python.

---

## Installing Packages

With the environment active, use `pip` normally — packages install only into the virtual environment:

```bash
pip install requests
pip install flask==3.0.0
pip install numpy pandas matplotlib
```

---

## Managing Dependencies

### Save dependencies to a file

```bash
pip freeze > requirements.txt
```

### Install from a requirements file

```bash
pip install -r requirements.txt
```

### View installed packages

```bash
pip list
```

### Check where a package is installed

```bash
pip show requests
```

---

## Project Structure (Recommended)

```
my_project/
├── venv/               ← virtual environment (do NOT commit this)
├── src/
│   └── main.py
├── requirements.txt    ← commit this
├── .gitignore
└── README.md
```

---

## `.gitignore` — Don't Commit Your `venv`

Add this to your `.gitignore`:

```
venv/
.venv/
__pycache__/
*.pyc
```

The virtual environment folder can be large and is machine-specific. Always recreate it from `requirements.txt` instead.

---

## Deleting a Virtual Environment

Simply delete the folder:

```bash
# macOS / Linux
rm -rf venv

# Windows
rmdir /s /q venv
```

---

## Alternative Tools

| Tool | Description |
|------|-------------|
| **`venv`** | Built-in, simple, no extra install needed |
| **`virtualenv`** | Faster, more features, supports older Python |
| **`pipenv`** | Combines `pip` + `venv`, uses `Pipfile` |
| **`conda`** | Popular in data science, manages non-Python deps too |
| **`poetry`** | Modern dependency management with `pyproject.toml` |
| **`uv`** | Blazing-fast drop-in replacement for pip + venv |

---

## Quick Reference

```bash
# Create
python -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install a package
pip install <package>

# Save dependencies
pip freeze > requirements.txt

# Install from file
pip install -r requirements.txt

# Deactivate
deactivate

# Delete
rm -rf venv
```

---

## Troubleshooting

**`python` not found after activation**
→ Try `python3` instead, or check your Python installation.

**PowerShell says "running scripts is disabled"**
→ Run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**Packages installed but not found**
→ Make sure the environment is activated (`which python` should point inside `venv/`).

**`pip` installing to the wrong place**
→ Use `python -m pip install` instead of just `pip` to ensure the right interpreter is used.

---