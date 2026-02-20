# Interpreter from scratch

A Lox interpreter in Python, following [Crafting Interpreters](https://craftinginterpreters.com/). Implements the **tokenize** command for the scanning phase.

## Run

```bash
./run.sh tokenize <file.lox>
```

Example:

```bash
echo 'var x = 42;' > test.lox
./run.sh tokenize test.lox
```

## Requirements

- Python 3.9+
