# 138. Copy List with Random Pointer

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Linked List + Hash Map**

## 📌 Problem

We are given a linked list where every node has two pointers:

- `next` → the next node in the list
- `random` → **any** node in the list (or `None`)

We must build a **deep copy**: brand new nodes with the same values, where the new `next` and `random` pointers point only to new nodes, never to the original ones.

```text
original:  7 → 13 → 11
random:    13.random = 7,  11.random = 7

copy:      7' → 13' → 11'
random:    13'.random = 7',  11'.random = 7'
```

The hard part is `random`: it may point **forward or backward**, to a node we have not copied yet.

## 💡 Approach

We use a hash map from **original node → its copy**.

1. Create the map `copies = {None: None}`. Mapping `None` to `None` means a missing `next` or `random` needs no special case.
2. **First pass:** walk the list and create a new node for every original node, storing `copies[node] = Node(node.val)`.
3. **Second pass:** walk the list again and, for each original node, set:

```python
copies[node].next = copies[node.next]
copies[node].random = copies[node.random]
```

4. Return `copies[head]`, the copy of the head (`None` for an empty list).

Because every copy already exists after the first pass, the second pass can connect pointers in any direction without worrying about order.

## 🔎 Why Use a Hash Map?

A `random` pointer can lead anywhere, so while walking the list we cannot know whether its target has been copied yet.

The hash map answers one question in `O(1)`:

```text
"Which new node corresponds to this old node?"
```

Splitting the work into **create all nodes** and then **connect all pointers** removes the ordering problem completely.

## ⏱️ Complexity

**Time:** `O(n)`

We traverse the list twice, and each dictionary lookup/insert is `O(1)` on average.

**Space:** `O(n)`

The map stores one entry per node (the copied nodes are also `O(n)`, but they are the required output).

## 🔑 Key Takeaway

When a structure has pointers that can jump to arbitrary nodes, **keep a map from old node to new node**, then build the nodes first and connect them second.

This is the same idea as **Two Sum**, where a hash map remembers what we have seen for fast lookup. Here the map is `old node → new node`.

> **Copy every node first → use a map to translate old pointers into new ones → connect them in a second pass.**
