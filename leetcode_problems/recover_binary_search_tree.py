# Difficulty: Hard
"""
LeetCode Problem 99: Recover Binary Search Tree

You are given the root of a binary search tree (BST), where the values of exactly two nodes 
of the tree were swapped by mistake. Recover the tree without changing its structure.
"""

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def recoverTree(self, root):
        """
        :type root: TreeNode
        :rtype: void Do not return anything, modify root in-place instead.
        """

        first, second, prev = None, None, None
        def inorder(root):
            nonlocal first, second, prev
            if root:
                inorder(root.left)
                if prev is not None and root.val < prev.val:
                    if first is None:
                        first = prev
                    second = root
                prev = root
                inorder(root.right)

        inorder(root)
        if first and second:
            first.val, second.val = second.val, first.val