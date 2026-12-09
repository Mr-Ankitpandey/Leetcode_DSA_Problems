class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        currAltitude = 0
        maxAltitude = 0
        for i in range(len(gain)):
            currAltitude += gain[i]
            if currAltitude > maxAltitude:
                maxAltitude = currAltitude
        return maxAltitude
