# 19. Remove Nth Node From End of List

## 🟡 Difficulty

**Medium**

## 🧠 Pattern

**Linked List + Two Pointers with a Fixed Gap**

## 📌 Problem

Given the head of a linked list, remove the `n`-th node **counting from the end**, and return the head of the list.

For example:

```text
head = 1 → 2 → 3 → 4 → 5
n = 2
```

The second node from the end is `4`, so the result is:

```text
1 → 2 → 3 → 5
```

## 💡 Approach

A linked list can only be walked forwards, so we cannot count from the end directly. One option is to walk the list once to find its length and then walk it again. We can do it in **one pass** by keeping two pointers a fixed distance apart.

1. Create a **dummy node** that points to `head`.
2. Start `slow` at the dummy node and `fast` at `head`.
3. Move `fast` forward `n` steps.
4. Move `slow` and `fast` forward together until `fast` becomes `None`.
5. Now `slow` is just **before** the node to remove, so skip over it with `slow.next = slow.next.next`.
6. Return `dummy.next`.

For example, with `1 → 2 → 3 → 4 → 5` and `n = 2`:

```text
start:        slow = dummy, fast = 1
fast + 2:     slow = dummy, fast = 3
move both:    slow = 1,     fast = 4
move both:    slow = 2,     fast = 5
move both:    slow = 3,     fast = None   → stop
remove:       3.next skips 4 and points to 5
```

## 🔎 Why Use a Dummy Node?

If `n` equals the length of the list, the node to remove is the **head** itself, and there is no node in front of it.

With a dummy node in front of the list, every node, including the head, has a previous node. The same line of code handles every case, and returning `dummy.next` gives the correct head even when the old one was removed.

## ⏱️ Complexity

**Time:** `O(L)`

where `L` is the number of nodes. `fast` walks the list exactly once, and `slow` follows behind it.

**Space:** `O(1)`

Only the dummy node and two pointers are used, no matter how long the list is.

## 🔑 Key Takeaway

To find a position measured **from the end** of a linked list, put two pointers `n` steps apart and move them together. When the front one reaches the end, the back one is exactly where you need it.

This combines two earlier ideas:

- **Two pointers on a list:** as in Linked List Cycle, but here both move at the same speed with a fixed gap.
- **Dummy node:** as in Merge Two Sorted Lists, to avoid special cases at the head.

> **Open a gap of n → move both pointers together → unlink the node after the slow one.**
