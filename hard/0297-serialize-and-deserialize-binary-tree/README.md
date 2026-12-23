# 297. Serialize and Deserialize Binary Tree

## 🔴 Difficulty

**Hard**

## 🧠 Pattern

**Tree + Pre-order DFS with Null Markers**

## 📌 Problem

Design a `Codec` with two methods:

- `serialize(root)` turns a binary tree into a string.
- `deserialize(data)` turns that string back into the **exact same tree**.

We are free to choose the string format, as long as the round trip works.

```text
      1
     / \
    2   3
       / \
      4   5
```

can become:

```text
"1,2,N,N,3,4,N,N,5,N,N"
```

where `N` stands for "no child here".

## 💡 Approach

A list of values alone is ambiguous: many different trees share the same pre-order values. The fix is to **also record the missing children** with a marker (`N`). With the markers, the pre-order sequence describes exactly one tree.

**Serialize**

1. Start with a stack holding `root`.
2. Pop a node. If it is `None`, write `N`.
3. Otherwise write its value, then push its **right** child and then its **left** child, so the left subtree is written first.
4. Join all tokens with commas. An empty tree becomes just `"N"`.

**Deserialize**

1. Split the string by commas. If the first token is `N`, the tree is empty.
2. Create the root from the first token.
3. Keep a stack of "slots" still to be filled, each one a `(parent, is_left)` pair. Start with the root's right slot and then its left slot on top.
4. Pop a slot and read the next token:
   - `N` means that slot stays `None`.
   - Otherwise create a node, attach it to the parent on the correct side, and push the new node's right slot and then its left slot.
5. Because slots are popped in the same order the tokens were written (node, whole left subtree, whole right subtree), every token lands in the right place.

Both directions use an explicit stack instead of recursion, so a tree of 10,000 nodes in a straight line cannot hit Python's recursion limit.

## 🔎 Why Use Null Markers?

Take the trees `1 → left 2` and `1 → right 2`. Their pre-order values are both `1, 2`.

With markers they differ:

```text
1 → left 2   : "1,2,N,N,N"
1 → right 2  : "1,N,2,N,N"
```

The `N` tokens tell the decoder **when a subtree ends**, which is exactly the information that is missing from the plain values.

## ⏱️ Complexity

**Time:** `O(n)`

Each node is visited once when serializing and once when deserializing. Each `None` child also produces one token, so there are at most `2n + 1` tokens in total.

**Space:** `O(n)`

The string and the token list hold `O(n)` entries, and the explicit stack can grow to `O(n)` for a skewed tree.

## 🔑 Key Takeaway

To rebuild a tree from a single traversal, the traversal must also record **where the tree stops**. Writing a marker for every missing child makes a plain pre-order walk enough.

This is the reverse side of **Construct Binary Tree from Preorder and Inorder Traversal**: there we needed a second traversal to remove the ambiguity, here we remove it by writing the empty children into the first one.

> **Walk the tree in pre-order → write a marker for every empty child → read the tokens back in the same order to rebuild it.**
