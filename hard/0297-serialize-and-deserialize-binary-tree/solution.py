"""
Serialization is the process of converting a data structure or object into a sequence of bits so that it can be stored in a file or memory buffer, or transmitted across a network connection link to be reconstructed later in the same or another computer environment.

Design an algorithm to serialize and deserialize a binary tree. There is no restriction on how your serialization/deserialization algorithm should work. You just need to ensure that a binary tree can be serialized to a string and this string can be deserialized to the original tree structure.

Clarification: The input/output format is the same as how LeetCode serializes a binary tree. You do not necessarily need to follow this format, so please be creative and come up with different approaches yourself.

Example 1:

Input: root = [1,2,3,null,null,4,5]
Output: [1,2,3,null,null,4,5]

Example 2:

Input: root = []
Output: []

Constraints:

The number of nodes in the tree is in the range [0, 10^4].

-1000 <= Node.val <= 1000
"""

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.

        :type root: TreeNode
        :rtype: str
        """
        tokens = []
        stack = [root]
        # Iterative pre-order, so a skewed tree cannot hit the recursion limit.
        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("N")
                continue
            tokens.append(str(node.val))
            # Push right first so the left subtree is written first.
            stack.append(node.right)
            stack.append(node.left)
        return ",".join(tokens)

    def deserialize(self, data):
        """Decodes your encoded data to tree.

        :type data: str
        :rtype: TreeNode
        """
        tokens = data.split(",")
        if tokens[0] == "N":
            return None
        root = TreeNode(int(tokens[0]))
        # Each entry is a node and whether its left (True) or right (False)
        # child is the next one to read from the pre-order tokens.
        stack = [(root, False), (root, True)]
        i = 1
        while stack:
            parent, is_left = stack.pop()
            token = tokens[i]
            i += 1
            if token == "N":
                continue
            child = TreeNode(int(token))
            if is_left:
                parent.left = child
            else:
                parent.right = child
            # The child's left subtree is read first, then its right one.
            stack.append((child, False))
            stack.append((child, True))
        return root


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
