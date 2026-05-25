# Python Developer Portal

A beginner-friendly Python repository with Hello World, **pip_3.11** setup, and foundational Data Structures & Algorithms (DSA) examples.

**Repository:** [python-developer-portal](https://github.com/IshikaPanwar/python-developer-portal)

## Python Version

This project targets **Python 3.11**. Use `pip_3.11` (or `pip` from a Python 3.11 installation) for dependencies.

Verify your version:

```bash
python --version
```

You should see `Python 3.11.x`.

## pip_3.11 Setup

1. Install [Python 3.11](https://www.python.org/downloads/) and ensure it is on your `PATH`.
2. Confirm pip is available for 3.11:

   ```bash
   python -m pip --version
   ```

   On some systems the executable is named `pip3.11`:

   ```bash
   pip3.11 --version
   ```

3. (Recommended) Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows (PowerShell):**

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   source .venv/bin/activate
   ```

## Install Dependencies

From the repository root:

```bash
pip install -r requirements.txt
```

Developer portal build settings:

| Setting          | Value                              |
|------------------|------------------------------------|
| Build toolchain  | `python pip_3.11`                  |
| Build command    | `pip install -r requirements.txt`  |
| Output directory | *(leave empty)*                    |

## How to Run the Project

```bash
# Welcome message
python main.py

# DSA examples (run as modules from repo root)
python -m dsa.array_example
python -m dsa.binary_search
python -m dsa.bubble_sort
python -m dsa.linked_list
python -m dsa.stack_example
python -m dsa.queue_example
```

Expected `main.py` output:

```
Hello, Welcome to Python Developer Portal
```

## Project Structure

```
python-developer-portal/
├── README.md
├── .gitignore
├── .python-version
├── requirements.txt
├── main.py
└── dsa/
    ├── __init__.py
    ├── array_example.py
    ├── binary_search.py
    ├── bubble_sort.py
    ├── linked_list.py
    ├── stack_example.py
    └── queue_example.py
```

## DSA Examples

| Module               | What it demonstrates                                      |
|----------------------|-------------------------------------------------------------|
| `dsa/array_example`  | Lists, traversal with `enumerate`, finding the maximum value |
| `dsa/binary_search`  | Search in a **sorted** list by halving the search range     |
| `dsa/bubble_sort`    | Simple comparison-based sort with early exit                |
| `dsa/linked_list`    | Singly linked list with `add_last` and traversal            |
| `dsa/stack_example`  | LIFO stack using a list: push, peek, pop                    |
| `dsa/queue_example`  | FIFO queue using `collections.deque`                        |

## Branches

| Branch          | Focus                                           |
|-----------------|-------------------------------------------------|
| `main`          | Complete project (default)                    |
| `hello-world`   | Getting started with `main.py`                  |
| `dsa-basics`    | Data structures and algorithms in `dsa/`        |
| `python-setup`  | Python 3.11 and `requirements.txt` setup      |
| `algorithms`    | DSA examples plus algorithms index              |

## Quick Start

1. Clone the repository:

   ```bash
   git clone https://github.com/IshikaPanwar/python-developer-portal.git
   cd python-developer-portal
   ```

2. Install Python 3.11 and dependencies: `pip install -r requirements.txt`
3. Run: `python main.py`
4. Explore DSA modules under `dsa/`

## License

This project is provided for learning and use in the developer portal.
