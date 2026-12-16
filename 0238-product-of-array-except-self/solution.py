class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        prefixProd = [1]*len(nums)
        suffixProd = [1]*len(nums)
        for i in range (len(nums)):
            prefixProd[i] = 1 if i == 0 else prefixProd[i-1] * nums[i-1]
        for i in range(len(nums)-1, -1,-1):
            suffixProd[i] = 1 if i == len(nums)-1 else suffixProd[i+1] * nums[i+1]

        for i in range(len(nums)):
            nums[i] = prefixProd[i] * suffixProd[i]
        return nums
            

