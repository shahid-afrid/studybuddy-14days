# Python basics: lists, dictionaries and sets

Source: [The Python Tutorial — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)

Choose a collection based on how the data will be used:

- A **list** keeps an ordered, changeable sequence. Use `append()` to add an item and `pop()` to remove one.
- A **tuple** keeps an ordered sequence that is usually treated as fixed.
- A **dictionary** maps keys to values, such as a student’s name to their score.
- A **set** stores distinct items and is useful for removing duplicates or checking membership.

```python
scores = {"Asha": 82, "Ravi": 74}
topics = ["lists", "loops", "lists"]
unique_topics = set(topics)
```

This page is a short study note based on the official tutorial; follow the source for the full explanation and examples.
