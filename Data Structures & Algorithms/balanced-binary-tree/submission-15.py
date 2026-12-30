# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #self.result = 0
        def dfs(curr):
            if not curr:
                return [True, 0]
            
            left, right = dfs(curr.left), dfs(curr.right)
            balanced = abs(left[1] - right[1])
            if (abs(left[1] - right[1]) <= 1 ) and left[0] and right[0]:
                return [True, 1+ max(left[1],right[1])]
            else:
                return [False,0]
        res = dfs(root)
        return res[0]
            
        

        