# 141. Linked List Cycle

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Linked List + Fast & Slow Pointers (Floyd's Cycle Detection)**

## 📌 Problem

Given the `head` of a singly linked list, determine whether the list contains a **cycle**, meaning some node can be reached again by following `next` pointers.

For example:

```text
3 → 2 → 0 → -4
    ↑          │
    └──────────┘
```

The tail points back to the node with value `2`, so the answer is `true`.

A list like `1 → 2 → 3 → None` ends, so the answer is `false`.

## 💡 Approach

Use two pointers that both start at `head`:

- `slow` moves **one** step at a time.
- `fast` moves **two** steps at a time.

1. Loop while `fast` and `fast.next` both exist, so we can safely move two steps.
2. Move `slow = slow.next` and `fast = fast.next.next`.
3. If `slow is fast`, the pointers met inside a cycle, so return `True`.
4. If the loop ends, `fast` fell off the end of the list, so there is no cycle. Return `False`.

```python
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True
return False
```

An empty list works naturally: `fast` is `None`, so the loop never runs.

## 🔎 Why Use Fast & Slow Pointers?

If there is no cycle, `fast` simply reaches the end.

If there is a cycle, both pointers eventually enter it. Inside the cycle, `fast` gains exactly **one node** on `slow` each step, so the gap between them shrinks by one every time. It cannot jump over `slow`, so they must meet.

This detects the cycle without remembering visited nodes, which answers the follow-up about constant memory.

## ⏱️ Complexity

**Time:** `O(n)`

Without a cycle, `fast` reaches the end after about `n / 2` steps. With a cycle, `slow` meets `fast` within a number of steps proportional to the list length.

**Space:** `O(1)`

Only two pointers are used, no matter how long the list is.

## 🔑 Key Takeaway

A hash set of visited nodes also solves this in `O(n)` time, but it costs `O(n)` memory. Two pointers moving at different speeds trade that memory for a neat chase: **if there is a loop, the faster pointer will lap the slower one.**

The same fast and slow idea later helps find the middle of a list, and it is the key to Find the Duplicate Number, where the array behaves like a linked list.

> **Move at two speeds → if they ever meet, there is a cycle → if fast runs out, there is none.**
