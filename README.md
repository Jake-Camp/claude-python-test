# Learn Python 🐍

Welcome! This is a hands-on, test-driven way to learn Python. You'll write real
code and get instant feedback on whether it works.

## How it works

- Each file in `lessons/` teaches one topic. Open it and read the instructions
  in the comments.
- Your job is to fill in the function bodies where it says `# YOUR CODE HERE`.
- Each lesson has a matching test in `tests/`. Run the tests to check your work.
- When a test passes, you got it right! When it fails, the message tells you
  what went wrong so you can fix it.

## The lessons (do them in order)

1. `lessons/lesson_01_variables.py` — variables and numbers
2. `lessons/lesson_02_strings.py` — working with text
3. `lessons/lesson_03_conditionals.py` — making decisions with `if`
4. `lessons/lesson_04_loops.py` — repeating things with loops
5. `lessons/lesson_05_functions.py` — writing your own functions

## Running the tests

Check a single lesson (start here while you work on lesson 1):

```bash
pytest tests/test_lesson_01_variables.py -v
```

Check everything at once:

```bash
pytest -v
```

The `-v` means "verbose" — it shows you each test by name and whether it
passed (green) or failed (red).

## Tips for beginners

- **Run the tests often.** Don't wait until you've written everything. Write one
  function, run the test, see it pass, move on.
- **Read the error messages.** Python tells you exactly which line broke and why.
  This is a skill — getting comfortable reading errors makes you a better coder.
- **Experiment.** Open a Python shell by typing `python3` and try things out.
  Type `print(2 + 2)` and hit enter. Play!

Have fun, and ask me whenever you're stuck or want the next set of lessons.
