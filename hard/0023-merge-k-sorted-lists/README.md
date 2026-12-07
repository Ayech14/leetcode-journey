# 23. Merge k Sorted Lists

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Linked List + Min-Heap**

## 📌 Problem

You are given `k` linked lists, each already sorted in ascending order. Merge them into **one sorted linked list** and return its head.

```text
lists = [1->4->5, 1->3->4, 2->6]

merged = 1->1->2->3->4->4->5->6
```

The input may be empty (`k = 0`) or contain empty lists.

## 💡 Approach

Merging two sorted lists is easy: compare the two front nodes and take the smaller one. With `k` lists we need the smallest among `k` front nodes, and a **min-heap** gives us that quickly.

1. Put the head of every non-empty list into a min-heap as a tuple:

   ```text
   (value, list index, node)
   ```

   The list index is only a tie-breaker. When two values are equal, Python would otherwise try to compare two `ListNode` objects, which fails.

2. Create a `dummy` node and a `tail` pointer, so the head of the result needs no special case.
3. While the heap is not empty:
   - Pop the smallest node and attach it to `tail`.
   - Move `tail` to that node.
   - If the popped node has a `next`, push that next node onto the heap.
4. Return `dummy.next`.

The heap never holds more than one node from each list, so it has at most `k` entries. Existing nodes are re-linked, not copied.

## 🔎 Why Use a Heap?

At every step we need **the smallest of the current front nodes** of all lists.

Scanning all `k` fronts each time costs `O(k)` per node. A heap finds and removes the minimum in `O(log k)`, and inserting the replacement node also costs `O(log k)`.

## ⏱️ Complexity

**Time:** `O(N log k)`

where `N` is the total number of nodes. Each node is pushed and popped once, and each heap operation costs `O(log k)`. Building the initial heap takes `O(k)`.

**Space:** `O(k)`

The heap holds at most one node per list. The merged list reuses the original nodes.

## 🔑 Key Takeaway

When you repeatedly need **the smallest item among several sorted sources**, keep only each source's current front in a min-heap, pop the smallest, then refill from the source it came from.

This builds directly on **Merge Two Sorted Lists**: the same dummy-node and tail technique, with a heap replacing the two-way comparison.

> **Keep only the front of each list in a heap → pop the smallest → push its successor.**
