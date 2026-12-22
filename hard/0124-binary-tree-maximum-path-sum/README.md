# 124. Binary Tree Maximum Path Sum

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Tree DFS (Post-order) + Dynamic Programming on Trees**

## 📌 Problem

Given the root of a binary tree, find the **maximum sum of any path**.

A path is a chain of connected nodes that never visits a node twice. It can start and end anywhere, and it does **not** have to pass through the root. Node values can be negative.

```text
        -10
        /  \
       9    20
           /  \
          15   7
```

The best path is `15 → 20 → 7`, with a sum of `42`.

## 💡 Approach

Every path has a **highest node**, the one where the path "bends". So if we can compute the best path bending at every node, the answer is the largest of them.

For each node we need one helper value:

```text
gain[node] = best sum of a path that starts at node and only goes DOWN
```

A parent can only extend into **one** child's branch, so `gain` uses just one side.

Processing each node after both of its children (post-order):

1. Read the children's gains. If a gain is negative, use `0` instead, which means "don't take that branch":

   ```python
   left = max(gain[node.left], 0)
   right = max(gain[node.right], 0)
   ```

2. The best path that **bends at this node** uses both branches. Update the answer:

   ```python
   best = max(best, node.val + left + right)
   ```

3. Store the gain that is passed up to the parent, which can only continue down one side:

   ```python
   gain[node] = node.val + max(left, right)
   ```

`best` starts at the root's value, so an all-negative tree correctly returns its largest single node.

The traversal is written **iteratively** with an explicit stack of `(node, children_done)` pairs. A tree with 30,000 nodes can be a straight line, which would exceed Python's default recursion limit. A missing child has `gain[None] = 0`.

## ⏱️ Complexity

**Time:** `O(n)`

Each node is pushed and processed a constant number of times, and each step does `O(1)` work.

**Space:** `O(n)`

The `gain` dictionary stores one value per node, and the stack can also grow to the height of the tree, up to `n` for a skewed tree.

## 🔑 Key Takeaway

This problem has **two different quantities** hiding in one DFS:

- what we **report upward**: a path that can only go down one side
- what we **record as a candidate answer**: a path that bends at this node and uses both sides

Whenever the answer for a tree can bend at any node but the value passed to the parent cannot, compute the local best at each node and return the restricted version upward.

It builds on earlier tree problems:

- **Diameter of Binary Tree:** the same "bend at each node" idea, but counting edges instead of values.
- **Balanced Binary Tree:** a post-order DFS where each node uses its children's results.

The difference here is that negative values mean we must be willing to **drop** a branch.

> **Solve the children first → take only helpful branches → record the bent path → pass up one straight branch.**
