# 703. Kth Largest Element in a Stream

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Min-Heap of Size k**

## 📌 Problem

Scores arrive one at a time. After each new score, we must report the **kth largest score seen so far**.

```text
k = 3
scores so far = [4, 5, 8, 2]

add(3)  → pool [2, 3, 4, 5, 8]  → 3rd largest is 4
add(5)  → pool [2, 3, 4, 5, 5, 8] → 3rd largest is 5
```

The class is created with `k` and the initial scores, then `add(val)` is called many times.

## 💡 Approach

Sorting everything after every `add` would be wasteful. We only care about the **k largest scores**, and among those, the **smallest** one is the answer.

So we keep a **min-heap that never holds more than `k` scores**:

1. In `__init__`, store `k`, start with an empty heap, and feed every initial score through `add`.
2. In `add(val)`:
   - If the heap has fewer than `k` scores, push `val`.
   - Otherwise, if `val` is larger than the heap's root (`heap[0]`), replace the root with `val` using `heapq.heapreplace`.
   - Otherwise `val` is too small to be in the top `k`, so ignore it.
3. Return `heap[0]`.

The root of a min-heap is its smallest element. Since the heap holds exactly the `k` largest scores, the root is the **kth largest**.

```text
k = 3, heap after the initial [4, 5, 8, 2] → [4, 5, 8]   (2 was dropped)
add(3)  → 3 <= 4, ignore         → answer 4
add(5)  → 5 > 4, heap [5, 5, 8]  → answer 5
add(10) → 10 > 5, heap [5, 8, 10] → answer 5
```

## 🔎 Why Use a Min-Heap?

We need quick access to the **smallest of the top k scores**, and we need to be able to swap it out when a better score arrives.

A min-heap gives us:

- the smallest element at `heap[0]` in `O(1)`
- push / replace in `O(log k)`

A max-heap would put the wrong element at the top, and a sorted list would cost `O(n)` per insertion.

## ⏱️ Complexity

**Time:** `O(log k)` per `add` (and `O(n log k)` for the initial `n` scores)

Each push or replace on a heap of size at most `k` costs `O(log k)`. Reading the root is `O(1)`.

**Space:** `O(k)`

The heap never holds more than `k` scores, no matter how long the stream gets.

## 🔑 Key Takeaway

When a problem asks for the **kth largest** of a growing collection, keep only the `k` largest values in a **min-heap**. The root is the boundary between "in the top k" and "not in the top k".

The same idea with a **max-heap** helps for the kth smallest.

> **Keep only the k best → the smallest of them sits at the root → that root is the answer.**

This is the first Heap problem in this repo. Earlier problems such as **Top K Frequent Elements** also needed the "top k" of something, there with counting and sorting; a size-k heap is the tool that scales to a stream.
