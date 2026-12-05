class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sum_s=0
        result = []
        for i in range(len(nums)):
            sum_s +=nums[i]
            result.append(sum_s)
        return result
        
        


        