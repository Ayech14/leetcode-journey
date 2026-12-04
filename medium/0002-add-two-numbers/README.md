# 2. Add Two Numbers

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Linked List + Dummy Node + Carry**

## 📌 Problem

You are given two linked lists that each represent a non-negative integer. The digits are stored in **reverse order**, so the head of each list is the **ones digit**.

Add the two numbers and return the sum as a linked list in the same format.

```text
l1 = [2, 4, 3]   (342)
l2 = [5, 6, 4]   (465)

sum = [7, 0, 8]  (807)
```

## 💡 Approach

Because the digits are stored in reverse order, the lists already start at the ones place. That is exactly the order we use when adding by hand on paper, so we can add **digit by digit while walking both lists once**.

1. Create a `dummy` node and a `tail` pointer that starts at it. The dummy means the first real node needs no special case.
2. Keep a `carry`, starting at `0`.
3. Loop while `l1` exists, `l2` exists, **or** `carry` is non-zero:
   - Start `total` with the `carry`.
   - If `l1` still has a node, add its value and move `l1` forward.
   - If `l2` still has a node, add its value and move `l2` forward.
   - The new digit is `total % 10`, and the new carry is `total // 10`.
   - Append a new node holding the digit and move `tail` forward.
4. Return `dummy.next`.

```text
  2 → 4 → 3
+ 5 → 6 → 4

2 + 5 = 7, carry 0   → 7
4 + 6 = 10, carry 1  → 0
3 + 4 + 1 = 8        → 8
```

The `or carry` part of the loop condition handles a final carry, for example `5 + 5 = [0, 1]`. A shorter list is handled by treating its missing nodes as `0`.

## ⏱️ Complexity

**Time:** `O(max(m, n))`

We visit each node of the longer list once, and each step does constant work.

**Space:** `O(max(m, n))`

The result list has one node per digit of the sum, at most `max(m, n) + 1`. Apart from that output, we only use a few pointers.

## 🔑 Key Takeaway

When a problem asks you to build a **new linked list** one node at a time, a **dummy node plus a tail pointer** keeps the code simple. Here the reverse digit order lets us do **schoolbook addition with a carry** in a single pass.

This is the same dummy-node trick used in **Remove Nth Node From End of List**, and the same "walk two lists together" idea as **Merge Two Sorted Lists**.

> **Add the digits plus the carry → keep the ones digit → pass the rest along.**
