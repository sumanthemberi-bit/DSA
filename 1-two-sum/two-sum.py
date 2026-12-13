class Solution(object):
    def twoSum(self, nums, target):
        n = len(nums)

        if n < 2:
            return


        value_to_index = {}

        for current in range(n):
            complement = target - nums[current]

            if complement in value_to_index:
                return[value_to_index[complement], current]

            value_to_index[nums[current]] = current

        return []