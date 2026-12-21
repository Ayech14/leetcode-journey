"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

Example 1:

Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]

Example 2:

Input: preorder = [-1], inorder = [-1]
Output: [-1]

Constraints:

1 <= preorder.length <= 3000

inorder.length == preorder.length

-3000 <= preorder[i], inorder[i] <= 3000

preorder and inorder consist of unique values.

Each value of inorder also appears in preorder.

preorder is guaranteed to be the preorder traversal of the tree.

inorder is guaranteed to be the inorder traversal of the same tree.

"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # value -> index in inorder, so we can find a root's position in O(1).
        inorder_index = {val: i for i, val in enumerate(inorder)}

        root = TreeNode(preorder[0])
        # Each task: (node, its preorder index, inorder range [lo, hi] of its subtree).
        # Iterative, so a very deep (skewed) tree cannot hit the recursion limit.
        stack = [(root, 0, 0, len(inorder) - 1)]
        while stack:
            node, pre_i, lo, hi = stack.pop()
            mid = inorder_index[node.val]

            # Left subtree is inorder[lo:mid]; its root is the next preorder value.
            if lo < mid:
                node.left = TreeNode(preorder[pre_i + 1])
                stack.append((node.left, pre_i + 1, lo, mid - 1))

            # Right subtree is inorder[mid+1:hi+1]; its root comes right after
            # the whole left subtree in preorder.
            if mid < hi:
                right_i = pre_i + 1 + (mid - lo)
                node.right = TreeNode(preorder[right_i])
                stack.append((node.right, right_i, mid + 1, hi))
        return root
