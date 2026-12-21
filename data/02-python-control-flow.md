# Python basics: decisions, loops and functions

Source: [The Python Tutorial — More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html)

An `if` statement chooses what to do based on a condition. A `for` loop processes each item in a sequence. `range()` is useful when a loop needs a sequence of numbers. A function, defined with `def`, gives a reusable name to a block of code.

```python
def label_score(score):
    if score >= 50:
        return "pass"
    return "keep practising"

for topic in ["lists", "loops", "functions"]:
    print(topic)
```

Indentation marks which statements belong to a condition, loop or function. `break` exits a loop; `continue` skips to its next iteration.

This page is a short study note based on the official tutorial; follow the source for the full explanation and examples.
