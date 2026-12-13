class Solution(object):
    def sortColors(self, nums):
        zerocount = 0
        onecount = 0
        twocount = 0

        for value in nums:
            if value == 0:
                zerocount += 1
            if value == 1:
                onecount += 1
            if value == 2:
                twocount += 1

        index = 0

        for _ in range(zerocount):
            nums[index] = 0
            index += 1
        
        for _ in range(onecount):
            nums[index] = 1
            index += 1


        for _ in range(twocount):
            nums[index] = 2
            index += 1