class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        map = {
            0 : -1
        }
        prefixSum = 0
        maxLength = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                prefixSum -= 1
            else:
                prefixSum += 1

            if prefixSum in map:
                maxLength = max(maxLength, i - map[prefixSum])
            else:
                map[prefixSum] = i

        return maxLength

        
        
