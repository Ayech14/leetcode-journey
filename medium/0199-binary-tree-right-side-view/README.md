# 199. Binary Tree Right Side View

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Tree + BFS (Level Order Traversal)**

## 📌 Problem

Given the `root` of a binary tree, imagine standing on its **right side** and looking at the tree.

Return the values of the nodes you can see, ordered from top to bottom.

For example:

```text
        1
       / \
      2   3
       \   \
        5   4
```

From the right you see `1`, then `3`, then `4`, so the answer is `[1, 3, 4]`.

Note that a node on the left can still be visible if the right side is not deep enough:

```text
        1
       / \
      2   3
     /
    4
```

Here the answer is `[1, 3, 4]`, because `4` is the only node on its level.

## 💡 Approach

The node you see at each depth is simply the **rightmost node of that level**.

So we walk the tree one whole level at a time and keep the last node of every level:

1. If the tree is empty, return `[]`.
2. Start with `level = [root]`.
3. While the current level is not empty:
   - The last node in `level` is the rightmost one, so append its value to `result`.
   - Build `next_level` by going through the nodes of `level` from left to right and adding each node's left child, then its right child (when they exist).
   - Replace `level` with `next_level`.
4. Return `result`.

Because children are added in left-then-right order, the last node of every level is always the rightmost one.

For the first example:

```text
level: [1]       → last is 1 → result = [1]
level: [2, 3]    → last is 3 → result = [1, 3]
level: [5, 4]    → last is 4 → result = [1, 3, 4]
level: []        → stop
```

## 🔎 Why Walk Level by Level?

The question is about **"what is the last thing on each level?"**, and a level-by-level walk answers it directly.

Holding exactly one level at a time means we know where each level ends, so we never need to track depths or compare nodes on the left and right.

It also avoids recursion, so a tall tree cannot hit Python's recursion limit.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is placed in a level once and visited once.

**Space:** `O(w)`

where `w` is the maximum width of the tree, since we hold one level (plus the next one) at a time. In the worst case this is `O(n)`. The returned list only holds one value per level.

## 🔑 Key Takeaway

When a tree problem asks for **one value per level** (the rightmost, the leftmost, the maximum, the sum...), process the tree one whole level per loop iteration and pick that value from the level.

This is exactly the loop from **Binary Tree Level Order Traversal**. There we recorded every value of each level; here we only keep the **last** one.

> **Take the current level → keep its last node → collect the children as the next level.**
