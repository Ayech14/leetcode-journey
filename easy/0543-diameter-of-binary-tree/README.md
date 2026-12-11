# 543. Diameter of Binary Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Depth-First Search (Height Calculation)**

## 📌 Problem

Given the root of a binary tree, return its **diameter**: the number of **edges** on the longest path between any two nodes.

The path does not have to pass through the root.

For example:

```text
      1
     / \
    2   3
   / \
  4   5
```

The longest path is `4 → 2 → 1 → 3` (or `5 → 2 → 1 → 3`), which has `3` edges, so the answer is `3`.

## 💡 Approach

Any path has a **highest node** where it turns around. At that node, the path goes down into the left subtree and down into the right subtree.

So for each node, the longest path that bends there is:

```text
height(left) + height(right) + 2
```

where `height` counts edges, and the `+ 2` covers the two edges connecting the node to its children. A missing child has height `-1`, so a node with no child on that side adds `0` edges instead of `1`.

The answer is the **maximum of this value over every node**.

To get the heights we need children processed **before** their parent. Recursion would do this, but a tree with `10^4` nodes can be one long chain, which is deeper than Python's default recursion limit. So the solution is iterative:

1. If the tree is empty, return `0`.
2. Walk the tree with a stack and append each node to a list `order`. Every parent is added before its children.
3. Go through `order` **in reverse**, so children always come before their parents.
4. Keep a dictionary `height`, starting with `{None: -1}`.
5. For each node, read `left` and `right` heights from the dictionary.
6. Update the best answer with `left + right + 2`.
7. Store `height[node] = max(left, right) + 1`.

After the loop, `diameter` holds the answer.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is pushed, popped and processed exactly once, and each step does constant work.

**Space:** `O(n)`

The `order` list, the stack and the `height` dictionary all hold at most `n` nodes.

## 🔑 Key Takeaway

Many tree problems are solved by computing **one value per node from its children**, bottom-up, while a second value (the best answer so far) is updated along the way.

Here, the value returned upward is the **height**, but the answer is built from **both** children at each node.

This builds on **Maximum Depth of Binary Tree**: the diameter is the same height calculation, with one extra line that combines the two child heights.

> **Compute the heights of the children → combine them at each node → keep the best answer.**
