class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        result = 0

        for i in range(len(nums)):
            maxi = nums[i]
            mini = nums[i]
            for j in range(i,len(nums)):
                maxi = max(maxi,nums[j])
                mini = min(mini,nums[j])
                result += maxi - mini
        return result
