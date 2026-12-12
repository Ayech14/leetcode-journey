# 110. Balanced Binary Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Depth-First Search (Height Calculation)**

## 📌 Problem

Given a binary tree, decide whether it is **height-balanced**.

A tree is height-balanced if, for **every** node, the heights of its left and right subtrees differ by **at most 1**.

For example:

```text
    3
   / \
  9   20
     /  \
    15   7
```

is balanced, but:

```text
        1
       / \
      2   2
     / \
    3   3
   / \
  4   4
```

is not: the left subtree of the root has height `3`, the right one has height `1`.

## 💡 Approach

Checking every node by recomputing heights would repeat a lot of work. Instead, we compute each height **once** and check the balance rule at the same time.

1. If the tree is empty, it is balanced, so return `True`.
2. Walk the tree with a stack and record the nodes in `order` (parent before children).
3. Process `order` in reverse, so **children are always handled before their parent**.
4. Keep a dictionary `height`, where `height[None] = 0`.
5. For each node, read the heights of its two children:

```text
left  = height[node.left]
right = height[node.right]
```

6. If `abs(left - right) > 1`, this node is unbalanced, so return `False` immediately.
7. Otherwise store `height[node] = max(left, right) + 1`.
8. If every node passes the check, return `True`.

An explicit stack is used instead of recursion, so a very deep (skewed) tree of up to 5000 nodes cannot hit Python's recursion limit.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is pushed, popped and checked exactly once, and each dictionary lookup is `O(1)` on average.

**Space:** `O(n)`

The `order` list and the `height` dictionary each hold one entry per node.

## 🔑 Key Takeaway

When a tree property depends on information from the **children** (heights, sizes, sums), compute it **bottom-up** and use it right away, instead of recomputing it for every node.

This is the same height calculation as in **Diameter of Binary Tree**; only the check changes:

- **Diameter of Binary Tree:** track `left + right` at each node
- **Balanced Binary Tree:** compare `left` and `right` at each node

> **Compute the children first → combine their heights → check the rule at the parent.**
