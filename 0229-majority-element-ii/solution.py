class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        result = {}
        ans = []
        for num in nums:
            if num in result :
                result[num] = result[num] + 1
            else:
                result[num] = 1
            
        for value, count in result.items():
            if count > (n/3):
                ans.append(value)
        return ans
        
