class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results=[]
        def backtracking(start,path):
            if sum(path)==target:
                results.append(path.copy())
            if sum(path)>target:
                return
            for i in range(start,len(nums)):
                path.append(nums[i])
                backtracking(i,path)
                path.pop()

        backtracking(0,[])
        return results

        