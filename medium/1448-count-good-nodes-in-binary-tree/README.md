# 1448. Count Good Nodes in Binary Tree

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Tree + Depth-First Search (carrying state down the path)**

## 📌 Problem

Given the root of a binary tree, count the **good nodes**.

A node is good if no node on the path from the root down to it has a **larger** value. The root is always good.

```text
root = [3,1,4,3,null,1,5]

        3
       / \
      1   4
     /   / \
    3   1   5
```

The good nodes are `3` (root), `4`, `5` and the left-most `3`, so the answer is `4`. The `1`s are not good because a `3` sits above them.

## 💡 Approach

Whether a node is good depends only on **the largest value seen on the way down**. So we carry that maximum along with each node.

1. Start a stack with `(root, root.val)`: the node and the maximum value on its path.
2. Pop `(node, path_max)`.
3. If `node.val >= path_max`, nothing above it is larger, so it is good: add `1` to the count.
4. Compute `new_max = max(path_max, node.val)`.
5. Push the left and right children (if they exist) with `new_max`.
6. When the stack is empty, return the count.

We use an explicit stack instead of recursion because the tree can have up to `10^5` nodes and could be a long chain, which would exceed Python's recursion limit.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is pushed and popped exactly once, and each does `O(1)` work.

**Space:** `O(h)`

where `h` is the height of the tree. The stack holds the nodes still to visit, which is `O(n)` for a skewed tree and about `O(log n)` for a balanced one.

## 🔑 Key Takeaway

Some tree questions can't be answered by looking at a node alone. You need **information from its ancestors**. Instead of searching back up the tree, pass that information **down** as you traverse.

Earlier tree problems such as **Maximum Depth of Binary Tree** and **Balanced Binary Tree** passed answers *up* from the children. Here the state flows *down* from the parent: the running maximum.

> **Carry what the path has seen so far → compare the current node against it → pass the updated value to the children.**
