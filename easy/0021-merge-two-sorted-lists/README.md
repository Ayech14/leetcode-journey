# 21. Merge Two Sorted Lists

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Linked List + Two Pointers + Dummy Node**

## 📌 Problem

Given the heads of two sorted linked lists, merge them into one sorted list and return its head.

The merged list must be built by **splicing together the existing nodes**, not by creating new ones.

```text
list1 = 1 → 2 → 4
list2 = 1 → 3 → 4

merged = 1 → 1 → 2 → 3 → 4 → 4
```

Either list may be empty.

## 💡 Approach

Because both lists are already sorted, the next node of the merged list is always **the smaller of the two current heads**.

1. Create a `dummy` node and a `tail` pointer that starts at `dummy`.
2. While both `list1` and `list2` still have nodes:
   - Compare `list1.val` and `list2.val`.
   - Attach the smaller node to `tail.next` and move that list forward by one node.
   - Move `tail` onto the node we just attached.
3. When the loop ends, at most one list still has nodes. Since it is already sorted, attach it as is:

```python
tail.next = list1 or list2
```

4. Return `dummy.next`, which is the head of the merged list.

The `dummy` node is a placeholder that lets us attach the first node exactly like every other node, so we don't need a special case for the head.

## 🔎 Why Use a Dummy Node?

Without it, we would have to decide which list provides the head before starting the loop, and handle empty lists separately.

With a dummy node, the head is simply `dummy.next`, and the same code works when one or both lists are empty.

## ⏱️ Complexity

**Time:** `O(n + m)`

Each node of both lists is visited at most once, where `n` and `m` are the lengths of the two lists.

**Space:** `O(1)`

We only relink existing nodes and use a few pointers. No new nodes are created besides the single dummy node.

## 🔑 Key Takeaway

When you need to build a linked list from pieces of other lists, use a **dummy node plus a tail pointer** to append nodes one at a time.

This is the linked-list version of the merge step from merge sort, and the same two-pointer idea as comparing the fronts of two sorted sequences. It also builds on **Reverse Linked List**: both problems work by rewiring `next` pointers in a single pass instead of creating new nodes.

> **Compare the two fronts → attach the smaller one → advance, then attach whatever remains.**
