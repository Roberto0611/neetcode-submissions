''' For this approach we use backtracking, building each possible total. Starting always from the last added element so we dont get repeated answers'''
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res,path = [], []
        n = len(nums)
        nums.sort()

        def backtracking(start,total):
            # is the target or larger? 
            if total == target:
                res.append(path[:])
                return

            
            # add choices
            for i in range(start,n):
                total += nums[i]

                if total <= target:
                    path.append(nums[i])
                    backtracking(i,total)
                    total -= nums[i]
                    path.pop()
                else:
                    break
        
        backtracking(0,0)
        return res