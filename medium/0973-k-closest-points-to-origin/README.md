# 973. K Closest Points to Origin

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Heap / Priority Queue (Max-Heap of Size K)**

## 📌 Problem

Given a list of points on a 2D plane and an integer `k`, return the `k` points that are closest to the origin `(0, 0)`.

The answer may be returned in any order.

```text
points = [[3,3],[5,-1],[-2,4]], k = 2
```

The squared distances are `18`, `26` and `20`, so the two closest points are `[3,3]` and `[-2,4]`.

## 💡 Approach

We keep a **max-heap that never holds more than `k` points**. The root of the heap is always the *farthest* of the points we are currently keeping.

Python's `heapq` is a min-heap, so we store the **negated** distance to make the farthest point come out first.

For each point `(x, y)`:

1. Compute the squared distance:

```text
dist = x * x + y * y
```

2. Push `(-dist, x, y)` onto the heap.
3. If the heap now has more than `k` points, pop the root. That is the farthest point, so it can never be one of the `k` closest.

When every point has been processed, the heap contains exactly the `k` closest points. We strip the distances and return `[x, y]` for each entry.

We never take a square root: if `a < b` then `sqrt(a) < sqrt(b)`, so **squared distance gives the same ordering** and stays in exact integer arithmetic.

## 🔎 Why Use a Heap?

We do not need the points fully sorted. We only need to know **which `k` points to keep**, and to be able to throw away the worst of them quickly.

A max-heap gives us the current worst point in `O(1)` and removes it in `O(log k)`. Sorting everything would do more work than the question asks for.

## ⏱️ Complexity

**Time:** `O(n log k)`

Each of the `n` points is pushed once and popped at most once, and each heap operation costs `O(log k)` because the heap never grows beyond `k + 1` items.

**Space:** `O(k)`

The heap stores at most `k + 1` points at any time (not counting the returned list).

## 🔑 Key Takeaway

When a problem asks for the **top `k` of something**, keep a heap of size `k` instead of sorting everything. To keep the `k` *smallest* values, use a **max-heap**, so the worst candidate is always at the root, ready to be evicted.

This is the mirror image of **Kth Largest Element in a Stream**, where a min-heap of size `k` keeps the `k` largest values.

> **Push every candidate → if the heap is bigger than k, evict the worst → what remains is the answer.**
