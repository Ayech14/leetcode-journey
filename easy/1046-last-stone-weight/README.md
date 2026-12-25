# 1046. Last Stone Weight

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Heap / Priority Queue (Max-Heap)**

## 📌 Problem

Given an array `stones`, repeatedly take the **two heaviest stones** and smash them together:

- If they weigh the same, both are destroyed.
- Otherwise, the lighter one is destroyed and the heavier one shrinks to the **difference** of the two weights.

Continue until at most one stone remains. Return its weight, or `0` if no stones are left.

For example:

```text
stones = [2, 7, 4, 1, 8, 1]

smash 8 and 7 → 1    [2, 4, 1, 1, 1]
smash 4 and 2 → 2    [2, 1, 1, 1]
smash 2 and 1 → 1    [1, 1, 1]
smash 1 and 1 → 0    [1]
```

The last stone weighs `1`.

## 💡 Approach

Every turn we need the **heaviest stone**, and the stone we put back changes which one is heaviest next. A heap keeps the largest element available without re-sorting the whole list.

Python's `heapq` is a **min-heap**, so we store each weight as a **negative number**. The smallest negative number is then the heaviest stone.

1. Build a heap of negated weights with `heapify`.
2. While more than one stone is left:
   - Pop the heaviest stone `y`.
   - Pop the next heaviest stone `x`.
   - If `y != x`, push the leftover `y - x` back (negated).
3. If the heap is empty, return `0`. Otherwise return the weight of the single remaining stone.

```python
y = -heapq.heappop(heap)
x = -heapq.heappop(heap)
if y != x:
    heapq.heappush(heap, -(y - x))
```

## 🔎 Why Use a Heap?

We repeatedly ask the same question: **"what is the largest value right now?"**, while also inserting new values.

- Sorting once is not enough, because the new stone must be placed in the right position.
- Re-sorting every turn works, but it does more work than needed.

A heap gives us the largest item and lets us insert a new one, both in `O(log n)`.

## ⏱️ Complexity

**Time:** `O(n log n)`

Building the heap is `O(n)`. Each smash removes at least one stone, so there are at most `n - 1` rounds, and each round does a constant number of `O(log n)` heap operations.

**Space:** `O(n)`

The heap holds a copy of the stones.

## 🔑 Key Takeaway

When a process keeps asking for the **current largest (or smallest) item** while the collection changes, reach for a heap.

Since `heapq` only provides a min-heap, a max-heap is simulated by **negating the values**.

This is the same idea as the heap used in **Kth Largest Element in a Stream**: let the heap keep the extreme value ready instead of sorting again and again.

> **Need the biggest item again and again? → Put it in a heap → pop, process, push back.**
