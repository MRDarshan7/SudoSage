# SudoSage

A natural-language sysadmin assistant with a safety gate: describe what you
want done, get a reviewed, tiered, reversible plan before anything runs.

## Status

Phase 1 — project skeleton. `sage hello` is the only working command so far.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate     # .venv\Scripts\activate on Windows
pip install -e ".[dev]"
```

## Usage

```bash
sage hello
```
