class Solution(object):
    def rearrangeArray(self, nums):
        positive = 0
        negative = 1
        merged = [0] * len(nums)
        for num in nums:
            if num > 0:
                merged[positive] = num
                positive += 2
            else:
                merged[negative] = num
                negative += 2

        return merged
                

        
        