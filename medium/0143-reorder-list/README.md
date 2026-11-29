# 143. Reorder List

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Linked List + Fast/Slow Pointers + In-Place Reversal**

## 📌 Problem

Given the head of a singly linked list, reorder it **in place** so that it alternates between the first and the last remaining nodes:

```text
L0 → L1 → L2 → ... → Ln-1 → Ln
becomes
L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → ...
```

For example:

```text
[1, 2, 3, 4, 5]  →  [1, 5, 2, 4, 3]
```

We may not change node values, only the `next` pointers.

## 💡 Approach

A singly linked list cannot be walked backwards, so we can't simply grab the "last" node over and over. Instead we **split the list, reverse the back half, and merge**.

1. **Find the middle.** Move `slow` one step and `fast` two steps at a time. The loop runs while `fast.next and fast.next.next`, so `slow` ends on the last node of the first half (for odd lengths the middle node stays in the first half):

   ```text
   1 → 2 → 3 → 4 → 5
           ^slow
   ```

2. **Cut and reverse the second half.** Set `second = slow.next`, then `slow.next = None` to end the first half. Reverse `second` with the same previous / current loop used in Reverse Linked List:

   ```text
   first:  1 → 2 → 3
   second: 5 → 4
   ```

3. **Weave the halves together.** While `second` still has nodes, save both `next` pointers, then link `first → second → first_next`, and advance both pointers:

   ```text
   1 → 5 → 2 → 4 → 3
   ```

   The first half is never shorter than the second, so when `second` runs out, the remaining first-half node (if any) is already in place.

Lists with zero or one node are returned immediately.

## ⏱️ Complexity

**Time:** `O(n)`

Finding the middle, reversing the second half and merging each walk through the list once.

**Space:** `O(1)`

Only a few pointers are used. The nodes are re-linked in place; no extra list or stack is built.

## 🔑 Key Takeaway

This problem is a combination of three small linked-list tools:

- **Fast/slow pointers** to find the middle (as in Linked List Cycle)
- **Reversal** of a list segment (as in Reverse Linked List)
- **Merging** two lists by alternating nodes (a cousin of Merge Two Sorted Lists)

Hard-looking list problems are often just easy building blocks chained together.

> **Find the middle → reverse the back half → interleave the two halves.**
