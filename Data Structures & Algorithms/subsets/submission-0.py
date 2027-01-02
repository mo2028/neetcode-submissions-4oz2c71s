class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        subset = []

        def helper(subset, i):
            if i == len(nums):
                ans.append(subset.copy())
                return

            subset.append(nums[i])
            helper(subset, i+1)
            subset.pop()
            helper(subset, i+1)

        helper(subset, 0)

        return ans
        

        


        