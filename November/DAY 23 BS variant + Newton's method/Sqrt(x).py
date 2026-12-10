class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int

        #brute force
        i=0
        while i*i<=x:
            i+=1
        return i-1
        #TC:O(sqrt x)
        #SC:O(1)
        """
        # OPTIMAL
        low = 0
        high = x
        while low <= high:
            mid = (low + high) // 2
            if mid * mid == x:
                return mid
            elif mid * mid < x:
                low = mid + 1
            else:
                high = mid - 1
        return high
    # TC:O(log n)
    # SC:O(1)