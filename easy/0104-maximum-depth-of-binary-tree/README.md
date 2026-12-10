# 104. Maximum Depth of Binary Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Breadth-First Search (Level Order)**

## 📌 Problem

Given the `root` of a binary tree, return its **maximum depth**.

The maximum depth is the number of nodes along the longest path from the root down to the farthest leaf.

For example:

```text
    3
   / \
  9   20
     /  \
    15   7
```

has depth `3`, because the longest path is `3 → 20 → 15` (or `3 → 20 → 7`).

An empty tree has depth `0`.

## 💡 Approach

Instead of recursing, we walk the tree **one level at a time** and count how many levels there are.

1. If `root` is `None`, return `0`.
2. Start with `depth = 0` and `level = [root]`, the nodes on the current level.
3. While `level` is not empty:
   - Add `1` to `depth`, because we are standing on a new level.
   - Build `next_level` by collecting the non-empty `left` and `right` children of every node in `level`.
   - Replace `level` with `next_level`.
4. When there are no more children, `level` is empty and `depth` is the number of levels.

For the example above:

```text
level 1: [3]
level 2: [9, 20]
level 3: [15, 7]
level 4: []   → stop, depth = 3
```

## 🔎 Why Walk Level by Level?

The depth of a tree is exactly **the number of levels it has**, so counting levels answers the question directly.

It also avoids recursion. A tree with `10^4` nodes can be a single long chain, and a recursive solution would go as deep as Python's default recursion limit allows. The level-by-level loop uses a list instead of the call stack, so tall trees are not a problem.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is added to a level once and visited once.

**Space:** `O(w)`

where `w` is the maximum width of the tree, since we only hold one level (plus the next one) at a time. In the worst case this is `O(n)`.

## 🔑 Key Takeaway

Many tree questions ask for something about the **shape** of the tree. Processing the tree level by level gives a natural way to measure it: **one loop iteration equals one level**.

This is the same tree-walking idea as the recursive approach in **Invert Binary Tree**, but here we go across each level instead of down each branch. It is also the starting point for the level-order problems later in the Trees roadmap.

> **Process one level at a time → collect the children → count how many rounds it takes.**
