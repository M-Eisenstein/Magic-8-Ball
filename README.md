# Magic-8 Ball

Ask a yes-or-no question and get an answer from the Magic-8 Ball.

## Ways to ask

### On the website
Visit [the Magic-8 Ball website](https://m-eisenstein.github.io/Magic-8-Ball/), type your question and see what it says.

### With Python
1. Install Python 3.
2. In a terminal, go to the project folder.
3. Run:

```bash
python3 Magic 8 Ball.py
```

## What I learned

```python
print(".", end="", flush=True)
```

- `end=""` keeps the next print on the same line.
- `flush=True` shows the dot right away instead of waiting in a buffer.

Used with `time.sleep()`, this makes a "thinking..." animation.
