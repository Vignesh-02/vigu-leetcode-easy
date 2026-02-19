

# bit manipulation is done by shifting each bit to the right 
# This move is cpu efficient

# time complexity - O(1)
# space complexity - O(1)

class Solution:
    def hammingWeight(self, n):
        # number of values that are not zeroes
        res = 0
        # while n is not zero
        while n:
            print(bin(n))
            res += n % 2
            n = n >> 1
            # shifting by 1 bit
        return res


s = Solution()
val = s.hammingWeight(10001000101)
print(val)

# n = 100 & 011

# n = n & (n-1) is a trick to get 1 each time
class Solution1:
    def hammingWeight(self, n):
        res = 0
        while n:
            n = n & (n-1)
            res = res + 1
        return res


s = Solution1()
val = s.hammingWeight(10000001)
print(val)