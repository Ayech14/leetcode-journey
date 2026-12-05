# 287. Find the Duplicate Number

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Array as Linked List + Floyd's Cycle Detection (Slow/Fast Pointers)**

## 📌 Problem

Given an array `nums` of `n + 1` integers, where every value is between `1` and `n`, exactly one value is repeated. Return it.

The catch: we may **not modify the array** and may only use **constant extra space**.

```text
nums = [1, 3, 4, 2, 2]
output = 2
```

## 💡 Approach

Sorting, a hash set, or marking visited values would all be easy, but they either modify the array or use `O(n)` extra space.

Instead, view the array as a **linked list**: index `i` points to index `nums[i]`.

```text
nums = [1, 3, 4, 2, 2]

0 → 1 → 3 → 2 → 4 → 2 → 4 → ...
```

Because all values are in `[1, n]`, no node points back to index `0`, so we can always follow the pointers without leaving the array. And because two indices hold the same value, **two nodes point to the same next node**, which creates a cycle. The **entrance of the cycle is the duplicate number**.

This is the same idea as Linked List Cycle, followed by finding where the cycle starts:

1. Start `slow` and `fast` at index `0`.
2. **Phase 1:** move `slow` one step (`slow = nums[slow]`) and `fast` two steps (`fast = nums[nums[fast]]`) until they meet inside the cycle.
3. **Phase 2:** reset `slow` to `0`. Move both pointers one step at a time (`slow = nums[slow]`, `fast = nums[fast]`).
4. They meet at the cycle entrance, which is the duplicate. Return it.

Why phase 2 works: if the part before the cycle has length `a` and `fast` has travelled exactly twice as far as `slow` when they meet, then the distance from the meeting point onward to the cycle entrance equals `a` (modulo the cycle length). So walking from the start and from the meeting point at the same speed makes both arrive at the entrance together.

## ⏱️ Complexity

**Time:** `O(n)`

Each phase visits every node a constant number of times.

**Space:** `O(1)`

Only two integer pointers are used and the array is never modified.

## 🔑 Key Takeaway

When values in an array are valid indices of that same array, **the array is secretly a linked list**, and a repeated value means a cycle. Floyd's slow/fast pointers find the cycle in `O(n)` time and `O(1)` space.

This builds directly on **Linked List Cycle**, where we only asked "is there a cycle?". Here we also ask "where does it begin?".

> **Treat values as pointers → find the cycle with slow/fast → the cycle entrance is the answer.**
