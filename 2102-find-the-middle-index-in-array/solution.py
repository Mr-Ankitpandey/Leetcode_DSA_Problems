class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        arrSum = sum(nums)
        leftSum = 0
        for i in range (len(nums)):
            leftSum = 0 if i == 0 else leftSum + nums[i-1]
            rightSum = arrSum - leftSum - nums[i]

            if leftSum == rightSum :
                return i
        return -1
