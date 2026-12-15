# 235. Lowest Common Ancestor of a Binary Search Tree

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Binary Search Tree + Iterative Traversal**

## 📌 Problem

Given a binary search tree and two nodes `p` and `q`, find their **lowest common ancestor (LCA)**: the lowest node that has both `p` and `q` as descendants.

A node is allowed to be a descendant of itself, so if `p` is an ancestor of `q`, then `p` is the answer.

```text
        6
       / \
      2   8
     / \ / \
    0  4 7  9
      / \
     3   5

p = 2, q = 8  →  6
p = 2, q = 4  →  2
```

## 💡 Approach

A BST has a useful ordering: everything in the left subtree is **smaller** than the node, and everything in the right subtree is **larger**.

That means that at any node we can tell where `p` and `q` live just by comparing values.

Start at the root and repeat:

1. If **both** `p.val` and `q.val` are smaller than the current node, both targets are in the left subtree, so move to `node.left`.
2. If **both** are larger than the current node, both targets are in the right subtree, so move to `node.right`.
3. Otherwise, the two targets are on different sides of the current node (or one of them *is* the current node). This is the **split point**, so the current node is the LCA and we return it.

```python
while node:
    if p.val < node.val and q.val < node.val:
        node = node.left
    elif p.val > node.val and q.val > node.val:
        node = node.right
    else:
        return node
```

Because `p` and `q` are guaranteed to exist in the tree, we always reach a split point before running out of nodes.

## 🔎 Why Use the BST Ordering?

In a plain binary tree we would have to search both subtrees to find where `p` and `q` are.

In a BST, one comparison tells us which single side to follow, so we never explore the other side. We also don't need recursion: just one pointer walking down the tree.

## ⏱️ Complexity

**Time:** `O(h)`

where `h` is the height of the tree. We walk down one path from the root and never visit more than one node per level. For a balanced tree this is `O(log n)`, and for a completely skewed tree it is `O(n)`.

**Space:** `O(1)`

The loop only keeps a single pointer, with no recursion stack and no extra data structures.

## 🔑 Key Takeaway

When a tree is a **BST**, comparing values lets you discard half of the problem at every step, just like binary search on an array.

The LCA is simply the **first node where the paths to `p` and `q` stop going the same way**.

> **Both smaller → go left, both larger → go right, otherwise this node is the answer.**

Compare this with **Same Tree** and **Maximum Depth of Binary Tree**, which had to visit both children recursively. Here the BST property means we only follow one path.
