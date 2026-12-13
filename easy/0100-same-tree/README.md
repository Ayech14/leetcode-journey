# 100. Same Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Recursion (DFS)**

## 📌 Problem

Given the roots of two binary trees `p` and `q`, check whether they are the same.

Two trees are the same if they have the **same shape** and every pair of matching nodes holds the **same value**.

```text
p = [1,2]      q = [1,null,2]

  1              1
 /                \
2                  2
```

Both trees hold the values `1` and `2`, but `2` is a left child in one and a right child in the other, so they are **not** the same.

## 💡 Approach

Compare the two trees node by node, walking them in lockstep with recursion:

1. If **both** nodes are `None`, we reached the end of both branches at the same time, so they match: return `True`.
2. If **only one** node is `None`, the shapes differ: return `False`.
3. If the two values are different, return `False`.
4. Otherwise the roots match, so the trees are the same only if **both the left subtrees and the right subtrees** are the same:

```python
return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
```

The `and` short-circuits, so we stop as soon as one mismatch is found.

## ⏱️ Complexity

**Time:** `O(n)`

Each pair of nodes is visited at most once, where `n` is the number of nodes in the smaller tree (we stop at the first difference in shape).

**Space:** `O(h)`

The recursion stack goes as deep as the height `h` of the tree: `O(log n)` for a balanced tree and `O(n)` for a completely skewed one.

## 🔑 Key Takeaway

When a problem asks you to compare two trees, **walk both trees at the same time** and decide what to do for each pair of nodes. Handle the `None` cases first, then compare values, then recurse on the children.

This is the same recursive shape as the earlier tree problems:

- **Invert Binary Tree:** recurse on both children, then swap them.
- **Maximum Depth / Balanced Binary Tree:** recurse on both children, then combine their heights.
- **Same Tree:** recurse on both children of *two* trees, then combine the answers with `and`.

> **Check the base cases → compare the current nodes → recurse on both children.**
