# Ai

This repository now includes a small, local **Claude-like assistant starter**.
It is not a full frontier model, but it gives you a clean base for:

- conversational turn memory
- a strong system instruction style
- a helpful/safe assistant response pattern

## Run

```bash
python3 /home/runner/work/Ai/Ai/claude_like.py
```

Type messages and use `exit` to quit.

## Test

```bash
python3 -m unittest discover -s /home/runner/work/Ai/Ai/tests -p "test_*.py"
```