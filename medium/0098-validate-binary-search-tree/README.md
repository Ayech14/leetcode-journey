# 98. Validate Binary Search Tree

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Tree + DFS with Value Bounds**

## 📌 Problem

Given the root of a binary tree, decide whether it is a valid **binary search tree (BST)**.

For every node:

- everything in its left subtree must be **strictly less** than the node
- everything in its right subtree must be **strictly greater** than the node

For example:

```text
    5
   / \
  1   4
     / \
    3   6
```

is **not** valid, because `4` is in the right subtree of `5` but is smaller than `5`.

A common trap is to only compare each node with its direct children. In this tree:

```text
    5
   / \
  4   6
     / \
    3   7
```

every parent looks fine next to its children, but `3` is in the right subtree of `5`, so the tree is invalid.

## 💡 Approach

Each node must lie inside an allowed range `(low, high)`, and that range is inherited from **all** of its ancestors, not just its parent.

1. Start at the root with the widest possible range: `(-inf, +inf)`.
2. Pop a `(node, low, high)` entry from a stack.
3. If the node is `None`, skip it.
4. If `low < node.val < high` is false, return `False`. The comparisons are strict, so duplicates are rejected.
5. Push the children with tighter ranges:

```text
left child  → (low, node.val)    # must stay below the current value
right child → (node.val, high)   # must stay above the current value
```

6. If the stack empties without a violation, return `True`.

The traversal is iterative with an explicit stack, so a skewed tree with 10,000 nodes cannot hit Python's recursion limit.

## 🔎 Why Pass Down Bounds?

The BST rule is about the **whole subtree**, not just the immediate children.

Going down to the left, the upper limit becomes the current value. Going down to the right, the lower limit becomes the current value. The other limit is inherited unchanged, so the constraints from higher ancestors are never forgotten.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is pushed and checked once, with `O(1)` work per node.

**Space:** `O(h)`

The stack holds the pending nodes, which is proportional to the height `h` of the tree. This is `O(n)` in the worst case for a skewed tree.

## 🔑 Key Takeaway

When a rule about a node depends on **its ancestors**, carry that information down the traversal instead of re-checking it later.

This is similar to **Count Good Nodes in Binary Tree**, where the maximum value seen so far on the path was passed down. Here we pass down a **range** instead of a single number.

> **Pass the allowed range down → check each node against it → tighten the range for the children.**
