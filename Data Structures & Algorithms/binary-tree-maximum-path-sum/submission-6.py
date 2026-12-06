# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max_without_root = -float('inf')

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        max_with_root = self._maxPathSum(root)
        # sum2 = max(self.max_as_root.values())
        return max(max_with_root, int(self.max_without_root))
    
    def _maxPathSum(self, root: TreeNode) -> int:
        leftSum = 0
        rightSum = 0
        
        if root.left:
            leftSum = max(0, self._maxPathSum(root.left))
        if root.right:
            rightSum = max(0, self._maxPathSum(root.right))

        max_rooted_here = root.val + leftSum + rightSum
        self.max_without_root = max(self.max_without_root, max_rooted_here)

        max_extensible = root.val + max(leftSum, rightSum)
        
        return max_extensible