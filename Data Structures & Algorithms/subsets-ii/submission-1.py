class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        results = []
        def backtracking(start,path):
            if path not in results:
                results.append(path.copy())
            for i in range(start,len(nums)):
                path.append(nums[i])
                backtracking(i+1,path)
                path.pop()
        backtracking(0,[])            
        return results
        