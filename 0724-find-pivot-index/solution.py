class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        leftSum = 0
        rightSum = 0
        totalSum = 0
        for i in range(len(nums)):
            totalSum+=nums[i] 
        for i in range(len(nums)):
            leftSum +=nums[i]
            rightSum = totalSum-leftSum

            if leftSum - nums[i] == rightSum:
                return i

        return -1

        
