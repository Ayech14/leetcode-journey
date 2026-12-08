# 25. Reverse Nodes in k-Group

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Linked List + In-Place Reversal + Dummy Node**

## 📌 Problem

Given the head of a linked list and an integer `k`, reverse the nodes **k at a time** and return the new head.

If the number of remaining nodes is less than `k`, those last nodes stay exactly as they are. Only the nodes' links may change, not their values.

```text
head = [1, 2, 3, 4, 5], k = 3
output = [3, 2, 1, 4, 5]
```

The first three nodes are reversed. Nodes `4` and `5` are fewer than `k`, so they are left alone.

## 💡 Approach

We process the list one group at a time, rewiring links in place.

We create a **dummy node** in front of the head and keep a pointer `group_prev` to the node just before the current group. The dummy node means the first group needs no special case.

For each group:

1. Walk `k` steps from `group_prev` to find the group's last node, `kth`. If we run out of nodes, fewer than `k` remain, so we return `dummy.next`.
2. Remember `group_next = kth.next`, the first node after the group.
3. Reverse the `k` nodes. We start with `prev = group_next`, so the group's old first node ends up pointing at the rest of the list:

```python
prev, curr = group_next, group_prev.next
while curr is not group_next:
    curr.next, prev, curr = prev, curr, curr.next
```

4. Reconnect. `kth` is now the front of the reversed group, and the old first node (saved as `tail`) is its end:

```python
tail = group_prev.next
group_prev.next = kth
group_prev = tail
```

`tail` becomes the new `group_prev` for the next group.

For `[1, 2, 3, 4, 5]` with `k = 2`:

```text
dummy → 1 → 2 → 3 → 4 → 5
dummy → 2 → 1 → 3 → 4 → 5     (group 1 reversed)
dummy → 2 → 1 → 4 → 3 → 5     (group 2 reversed)
```

There is no third full group, so we stop and return `dummy.next`.

## 🔎 Why Check for `k` Nodes First?

If we reversed blindly, the final short group would also get reversed, which the problem forbids.

Looking ahead with `kth` **before touching any links** guarantees that we only reverse groups that are complete. The leftover nodes are never modified.

## ⏱️ Complexity

**Time:** `O(n)`

Each node is visited a constant number of times: once while looking ahead for `kth`, and once while being reversed.

**Space:** `O(1)`

We only use a few pointers (`dummy`, `group_prev`, `kth`, `prev`, `curr`, `tail`). Nothing grows with the input, which also answers the follow-up.

## 🔑 Key Takeaway

This problem is **Reverse Linked List** applied repeatedly to sub-segments. The new ideas are:

- Use a **dummy node** so the head can change without special cases.
- **Look ahead** to confirm a full group exists before changing anything.
- Start the reversal with `prev` set to the node *after* the group, so the group reconnects to the rest of the list automatically.

It builds on **Reverse Linked List** (a single reversal) and on the dummy-node habit from **Remove Nth Node From End of List** and **Merge Two Sorted Lists**.

> **Check the group is complete → reverse it in place → reconnect both ends → move on.**
