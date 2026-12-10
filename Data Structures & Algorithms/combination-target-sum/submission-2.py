class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res,path = [], []
        n = len(nums)

        def backtracking(start):
            # is the target?
            sum = 0
            
            for num in path:
                sum += num

            if sum == target:
                res.append(path[:])
                return
            
            if sum > target:
                return
            
            # add steps
            for i in range(start,n):
                path.append(nums[i])
                backtracking(i)
                path.pop()
        
        backtracking(0)
        return res