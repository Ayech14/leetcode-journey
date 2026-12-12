"""
Given a binary tree, determine if it is height-balanced.

Example 1:

Input: root = [3,9,20,null,null,15,7]
Output: true

Example 2:

Input: root = [1,2,2,3,3,null,null,4,4]
Output: false

Example 3:

Input: root = []
Output: true

Constraints:

The number of nodes in the tree is in the range [0, 5000].

-10^4 <= Node.val <= 10^4
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True

        # Collect nodes parent-first, so reversing gives children before parents.
        order = []
        stack = [root]
        while stack:
            node = stack.pop()
            order.append(node)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        # height[node] = number of nodes on the longest downward path.
        height = {None: 0}

        for node in reversed(order):
            left = height[node.left]
            right = height[node.right]
            # A subtree that is off by more than 1 makes the whole tree unbalanced.
            if abs(left - right) > 1:
                return False
            height[node] = max(left, right) + 1

        return True
