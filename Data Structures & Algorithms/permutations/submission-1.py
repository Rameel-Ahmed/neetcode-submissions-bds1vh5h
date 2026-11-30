class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results=[]
        def backtracking(path):
            if len(path)==len(nums):
                results.append(path.copy())
                return
            for i in range(len(nums)):
                if nums[i] in path:
                    continue
                path.append(nums[i])
                backtracking(path)
                path.pop()
        backtracking([])
        return results
        