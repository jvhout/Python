# CLAUDE.md

## Project Overview

**The Algorithms - Python** is an open-source educational repository implementing classic algorithms and data structures in Python. Implementations prioritize clarity and readability over performance — they are meant for learning, not production use.

- **License**: MIT
- **Python versions**: 2.7 and 3.6+ (many files use `from __future__ import print_function` for compatibility)
- **External dependencies**: None — all code uses the Python standard library only

## Repository Structure

The repository is organized by algorithm/topic category. Each top-level directory contains standalone Python files, one per algorithm:

```
Python/
├── arithmetic_analysis/    # Numerical methods (Newton's method, bisection, etc.)
├── binary_tree/            # Binary tree implementations
├── boolean_algebra/        # Boolean algebra operations
├── ciphers/                # Encryption algorithms (Caesar, RSA, Vigenere, etc.)
├── data_structures/        # Data structures with subdirectories:
│   ├── binary_tree/
│   ├── hashing/
│   ├── heap/
│   ├── linked_list/
│   ├── queue/
│   ├── stacks/
│   └── union_find/
├── digital_image_processing/
├── dynamic_programming/    # DP solutions (knapsack, LCS, etc.)
├── file_transfer_protocol/
├── Graphs/                 # Graph algorithms (BFS, DFS, Dijkstra, etc.)
├── hashes/                 # Hash functions (MD5, SHA1, etc.)
├── linear_algebra_python/  # Linear algebra library (Vector/Matrix classes)
├── machine_learning/       # ML implementations (KNN, NaiveBayes, etc.)
├── Maths/                  # Math utilities (additional)
├── maths/                  # Math algorithms (GCD, factorial, etc.)
├── matrix/                 # Matrix operations
├── networking_flow/        # Network flow algorithms
├── neural_network/         # Basic neural network implementations
├── other/                  # Miscellaneous (Tower of Hanoi, n-queens, etc.)
├── project_euler/          # Project Euler solutions (problem_01/ through problem_33/)
├── searches/               # Search algorithms (binary, linear, tabu, etc.)
├── simple_client/          # Client-server example
├── sorts/                  # Sorting algorithms (bubble, merge, quick, etc.)
├── strings/                # String algorithms
└── traversals/             # Tree/graph traversals
```

## Development Workflow

### Running Code

Each file is a standalone script. Run any algorithm directly:

```bash
python sorts/bubble_sort.py
python ciphers/caesar_cipher.py
```

Many files include `if __name__ == "__main__":` blocks with example usage or doctests.

### Running Tests

Tests use Python's built-in `unittest` module. Test files exist in:

- `searches/test_tabu_search.py`
- `data_structures/union_find/tests_union_find.py`
- `linear_algebra_python/src/tests.py`

Run a specific test file:

```bash
python -m unittest searches/test_tabu_search.py
python -m unittest data_structures/union_find/tests_union_find.py
```

Many algorithm files also contain **doctests** in their docstrings. Run them with:

```bash
python -m doctest sorts/bubble_sort.py -v
```

### Linting

The project uses **flake8** for linting:

```bash
pip install flake8

# Check for syntax errors and undefined names (hard failures)
flake8 . --count --select=E901,E999,F821,F822,F823 --show-source --statistics

# Full lint with warnings (non-blocking)
flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
```

**Key flake8 settings:**
- Max line length: **127 characters**
- Max cyclomatic complexity: **10**
- Hard errors: syntax errors (E901, E999) and undefined names (F821, F822, F823)

No other formatters or type checkers are configured (no black, mypy, ruff, or pylint).

### CI/CD

- **Travis CI** runs flake8 on Python 2.7 and 3.6
- **LGTM** performs static analysis with flake8
- No GitHub Actions workflows are configured
- The CI currently only runs linting — test execution is disabled in `.travis.yml` (`script: true`)

## Coding Conventions

### File Structure

- One algorithm per file
- Files are standalone and self-contained
- Use `from __future__ import print_function` for Python 2 compatibility where needed

### Naming

- **Functions and variables**: `snake_case`
- **Classes**: `PascalCase` (though some inconsistency exists, e.g., `Linked_List`)
- **Files**: `snake_case.py`
- **Directories**: Mixed (some `PascalCase` like `Graphs/`, `Maths/`; others `snake_case` like `sorts/`, `searches/`)

### Documentation

- Docstrings use the `:param` / `:return:` format
- Include **doctest examples** in docstrings where possible:

```python
def bubble_sort(collection):
    """Pure implementation of bubble sort algorithm in Python

    :param collection: some mutable ordered collection
    :return: the same collection ordered by ascending

    Examples:
    >>> bubble_sort([0, 5, 3, 2, 2])
    [0, 2, 2, 3, 5]
    >>> bubble_sort([])
    []
    """
```

- Inline comments explain non-obvious logic

### Code Style

- Prioritize **readability and educational value** over performance
- Keep implementations simple and verbose — avoid clever one-liners
- No type hints are used
- Standard library imports only (no third-party packages)

## Important Notes for AI Assistants

- This is **not a package** — there is no `setup.py`, `pyproject.toml`, or `requirements.txt`. Do not try to install it.
- Algorithm files are independent. Changes to one file should not affect others.
- When adding new algorithms, follow the existing pattern: one file per algorithm, with a docstring, doctest examples, and a `__main__` block.
- Maintain Python 2/3 compatibility where the existing code does so.
- Keep implementations educational — prefer clarity over optimization.
- Run `flake8` before committing to catch syntax errors and undefined names.
