# 226. Invert Binary Tree

## 🟢 Difficulty

**Easy**

## 🧠 Pattern

**Binary Tree + Recursion (DFS)**

## 📌 Problem

Given the root of a binary tree, **mirror** it: every node's left and right children are swapped, all the way down. Return the root of the inverted tree.

```text
Input:   [4,2,7,1,3,6,9]

      4                 4
     / \               / \
    2   7     →       7   2
   / \ / \           / \ / \
  1  3 6  9         9  6 3  1
```

## 💡 Approach

Every subtree of a tree is itself a tree, so the problem has the same shape at every node. We solve it recursively:

1. If `root` is `None`, there is nothing to invert, so return `None`.
2. Recursively invert the left subtree.
3. Recursively invert the right subtree.
4. Swap them: the inverted right subtree becomes `root.left` and the inverted left subtree becomes `root.right`.
5. Return `root`.

```python
left = self.invertTree(root.left)
right = self.invertTree(root.right)
root.left = right
root.right = left
```

The tree is modified in place, so the same root node is returned.

## 🔎 Why Use Recursion?

A tree is a **recursive structure**: a node plus a left tree and a right tree. The work at each node is tiny (swap two pointers), and the recursion takes care of visiting every node.

The base case, `None`, is what stops the recursion at the leaves.

## ⏱️ Complexity

**Time:** `O(n)`

Every node is visited exactly once, and the swap at each node is `O(1)`.

**Space:** `O(h)`

where `h` is the height of the tree. This is the recursion stack: `O(log n)` for a balanced tree and `O(n)` for a completely skewed one.

## 🔑 Key Takeaway

Most tree problems follow the same recipe: **handle the empty tree, solve the left and right subtrees recursively, then combine the results at the current node.**

Here "combine" simply means swapping the two children.

> **Base case on `None` → recurse on both children → combine at the current node.**

This is the first tree problem in the repo, and the template will come back in almost every problem that follows.
