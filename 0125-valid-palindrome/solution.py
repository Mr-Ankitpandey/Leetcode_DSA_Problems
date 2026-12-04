class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s1 = s.replace(" ", "").lower()
        s2 = "".join(char for char in s1 if char.isalnum())
        left = 0
        right = len(s2)-1
        while left < right:
            if s2[left] != s2[right]:
                return False
            else:
                left = left+1
                right = right - 1

        return True
        
