# 01 — Linear Structures

A **singly linked list** is a sequence of nodes in which each node stores a value and a pointer to the next node.

## Implemented operations

| Operation | Complexity |
| --- | --- |
| `prepend(value)` | O(1) |
| `append(value)` | O(n) |
| `find(value)` | O(n) |
| `delete(value)` | O(n) |
| `to_list()` | O(n) |
| `len(items)` | O(1) |

## Example

```python
from linked_list import LinkedList

items = LinkedList([10, 20])
items.prepend(5)
items.append(30)
print(items.to_list())  # [5, 10, 20, 30]
print(items.find(20))  # 2
items.delete(20)
```

## Test

From repository root:

```bash
python -m unittest discover -s 01-linear-structure -p 'test_*.py' -v
```
