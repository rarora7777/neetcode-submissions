# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max_extensible = {}
        self.max_as_root = {}

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        max_with_root = self._maxPathSum(root)
        # sum1 = max(self.max_extensible.values())
        sum2 = max(self.max_as_root.values())
        return max(max_with_root, sum2)
    
    def _maxPathSum(self, root: TreeNode) -> int:
        leftSum = 0
        rightSum = 0
        
        if root.left:
            leftSum = self._maxPathSum(root.left)
        if root.right:
            rightSum = self._maxPathSum(root.right)

        max_as_root = root.val + max(leftSum, 0) + max(rightSum, 0)
        self.max_as_root[id(root)] = max_as_root

        max_extensible = root.val + max(max(leftSum, rightSum), 0)
        # self.max_extensible[id(root)] = max_extensible
        
        return max_extensible