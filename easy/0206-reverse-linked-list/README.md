# 206. Reverse Linked List

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Linked List + Pointer Reversal**

## 📌 Problem

Given the head of a singly linked list, reverse the list and return the new head.

```text
1 → 2 → 3 → 4 → 5

becomes

5 → 4 → 3 → 2 → 1
```

An empty list stays empty.

## 💡 Approach

Instead of creating new nodes, we **flip each `next` pointer** while walking through the list once.

We keep two pointers:

- `previous`: the head of the already reversed part (starts as `None`)
- `current`: the node we are about to process (starts at `head`)

While `current` is not `None`:

1. Save `current.next` in `next_node`, because we are about to overwrite it.
2. Point `current.next` to `previous`.
3. Move `previous` to `current`.
4. Move `current` to `next_node`.

For `1 → 2 → 3`:

```text
previous = None, current = 1
1 → None            previous = 1, current = 2
2 → 1 → None        previous = 2, current = 3
3 → 2 → 1 → None    previous = 3, current = None
```

When `current` becomes `None`, `previous` is the head of the reversed list, so we return it.

## ⏱️ Complexity

**Time:** `O(n)`

Each node is visited exactly once.

**Space:** `O(1)`

Only a few pointers are used. The nodes are reused, not copied.

## 🔑 Key Takeaway

Reversing a linked list is about **not losing the rest of the list** while you rewire a pointer, so save the next node first.

The general pattern is:

> **Save the next node → flip the pointer → step forward.**

This `previous` / `current` pointer pair is the building block for many later linked list problems, such as reordering a list or reversing nodes in groups.
