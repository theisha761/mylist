# MeraList — Dynamic Array in Python

A custom dynamic array built from scratch in Python using `ctypes`, without using Python's built-in `list`. This was built as part of my DSA learning journey to deeply understand how arrays work under the hood.

---

## What it does

MeraList mimics the behaviour of Python's built-in list, implementing:

- **append** — add an element to the end
- **insert** — insert at a specific index
- **pop** — remove and return the last element
- **remove** — delete first occurrence of a value
- **find** — return index of an element (-1 if not found)
- **clear** — reset the list
- **sort** — sort in place (bubble sort)
- **min / max / sum** — aggregate operations
- **Indexing** — positive and negative (`L[0]`, `L[-1]`)
- **Slicing** — `L[1:4]`, `L[:3]`, `L[2:]`, `L[:-1]`
- **+ operator** — concatenate two MeraLists
- **extend** — append all elements from another MeraList
- **merge** — merge and sort two MeraLists

---

## How resizing works

The internal array starts with capacity 1. When it fills up, it resizes by adding 8 slots. This avoids creating a new array on every single append.

---

## Files

| File | Description |
|------|-------------|
| `mylist.py` | MeraList class implementation |
| `test.py` | Tests covering all operations |

---

## How to run

```bash
python test.py
```

No external libraries needed.

---

## Why I built this

I'm learning Data Structures and Algorithms in Python with a focus on understanding *why* things work, not just how to use them. Building this helped me understand memory allocation, amortized time complexity, and how Python lists actually behave internally.

---

