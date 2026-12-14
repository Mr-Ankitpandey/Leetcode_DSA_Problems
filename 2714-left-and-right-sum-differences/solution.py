class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        arrSum = sum(nums)
        leftSum = 0
        result = []

        for i in range(len(nums)):
            rightSum = arrSum - leftSum - nums[i]
            result.append(abs(leftSum - rightSum))
            leftSum += nums[i]

        return result
