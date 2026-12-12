class Solution(object):
    def majorityElement(self, nums):
        threshold = len(nums) // 2
        frequency = {}
        for candidate in nums:
            

            for num in nums:
                frequency[num] = frequency.get(num,0) + 1

                if frequency [num] > threshold:
                    return num

            return -1