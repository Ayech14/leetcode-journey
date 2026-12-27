# 215. Kth Largest Element in an Array

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Heap / Priority Queue (Min-Heap of size k)**

## 📌 Problem

Given an integer array `nums` and an integer `k`, return the **k-th largest element** in sorted order.

Duplicates count separately, so this is not the k-th *distinct* value.

```text
nums = [3, 2, 1, 5, 6, 4], k = 2
```

Sorted from largest: `6, 5, 4, 3, 2, 1`, so the 2nd largest is `5`.

## 💡 Approach

Instead of sorting everything, keep only the **k largest values seen so far** in a min-heap.

1. Create an empty heap.
2. For each number, push it onto the heap.
3. If the heap now holds more than `k` values, pop the smallest one. That value has at least `k` larger values, so it can never be the answer.
4. After all numbers are processed, the heap contains exactly the `k` largest values, and its root `heap[0]` is the smallest of them.

That root is the k-th largest element.

```text
nums = [3, 2, 1, 5, 6, 4], k = 2

push 3 -> [3]
push 2 -> [2, 3]
push 1 -> [1, 2, 3] -> pop 1 -> [2, 3]
push 5 -> [2, 3, 5] -> pop 2 -> [3, 5]
push 6 -> [3, 5, 6] -> pop 3 -> [5, 6]
push 4 -> [4, 5, 6] -> pop 4 -> [5, 6]

answer = heap[0] = 5
```

## 🔎 Why Use a Min-Heap?

We only care about the **boundary** between the k largest values and the rest.

A min-heap always gives us its smallest element in `O(1)` and removes it in `O(log k)`. Keeping the heap at size `k` means the smallest element in it is exactly that boundary, so we never need to order the whole array.

## ⏱️ Complexity

**Time:** `O(n log k)`

Each of the `n` numbers is pushed once and popped at most once, and each heap operation costs `O(log k)` because the heap never grows beyond `k + 1` elements.

**Space:** `O(k)`

The heap holds at most `k + 1` values.

## 🔑 Key Takeaway

When a problem asks for the **k-th largest** (or the top `k`) of something, a **min-heap of size `k`** is the go-to tool: the heap keeps the winners, and its root is the weakest winner.

This is the same idea as Kth Largest Element in a Stream, but applied to a fixed array. It is also the mirror of K Closest Points to Origin, where we keep the `k` smallest distances.

> **Keep only k candidates → evict the weakest → the root is your answer.**
