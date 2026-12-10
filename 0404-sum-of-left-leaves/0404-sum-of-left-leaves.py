# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root == None:
            return 0
        q = [root]
        s = 0
        while q:
            n = len(q)
            for i in range(n):
                node = q.pop(0)
                if node.left:
                    if node.left.left == None and node.left.right == None:
                        s += node.left.val
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return s