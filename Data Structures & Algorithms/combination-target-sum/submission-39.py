class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, total, currArr):
            if total == target:
                res.append(currArr.copy())
                return
            if total > target or i >= len(nums):
                return
            
            currArr.append(nums[i])
            dfs(i, total + nums[i], currArr)

            currArr.pop()
            dfs(i + 1, total, currArr)
        
        dfs(0, 0, [])
        return res