''' For this approach we use backtracking, building each possible sum. Starting always from the last added element so we dont get repeated answers'''
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res,path = [], []
        n = len(nums)

        def backtracking(start,sum):
            # is the target or larger? 
            if sum == target:
                res.append(path[:])
                return
            
            if sum > target:
                return
            
            # add choices
            for i in range(start,n):
                path.append(nums[i])
                backtracking(i,sum+nums[i])
                path.pop()
        
        backtracking(0,0)
        return res