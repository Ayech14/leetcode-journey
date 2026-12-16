# 102. Binary Tree Level Order Traversal

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Tree + Breadth-First Search (Level Order)**

## 📌 Problem

Given the `root` of a binary tree, return the values of its nodes **level by level**, from left to right.

For example:

```text
    3
   / \
  9   20
     /  \
    15   7
```

returns:

```text
[[3], [9, 20], [15, 7]]
```

An empty tree returns `[]`.

## 💡 Approach

We walk the tree **one level at a time**, keeping the nodes of the current level in a list.

1. Create an empty `result` list. If `root` is `None`, return it right away.
2. Start with `level = [root]`.
3. While `level` is not empty:
   - Append the values of all nodes in `level` to `result` as one inner list.
   - Build `next_level` by collecting the non-empty `left` and `right` child of every node in `level`, in order.
   - Replace `level` with `next_level`.
4. When a level has no children, `level` becomes empty and the loop ends.

For the example above:

```text
level: [3]        → result = [[3]]
level: [9, 20]    → result = [[3], [9, 20]]
level: [15, 7]    → result = [[3], [9, 20], [15, 7]]
level: []         → stop
```

Because children are added in left-then-right order, every level is already in the correct left-to-right order.

## 🔎 Why Walk Level by Level?

The answer is grouped by level, so the traversal should be too. Holding **exactly one level at a time** means we always know where one group ends and the next begins, with no need to store depths or track level sizes.

It also avoids recursion, so a very tall tree cannot hit Python's recursion limit.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is placed in a level once and visited once.

**Space:** `O(w)`

where `w` is the maximum width of the tree, since we hold one level (plus the next one) at a time. In the worst case this is `O(n)`. The returned `result` itself also holds all `n` values.

## 🔑 Key Takeaway

When a tree problem cares about **levels**, process the tree one whole level per loop iteration.

This is the same loop as in **Maximum Depth of Binary Tree**, where we only counted the rounds. Here we also **record each level's values**, which is the template for the other level-based tree problems, such as the right side view.

> **Take the current level → record its values → collect the children as the next level.**
