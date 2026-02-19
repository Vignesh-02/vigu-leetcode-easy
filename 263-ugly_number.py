#  an ugly number is a positive integer whose prime factors are limited to 2, 3 and 5

# input n = 6
# ouput: true
# Explanation: 6 = 2 * 3
#  6 is a ugly number


# Time Complexity = O(logn)
# Space Complexity = O(1)

class Solution:
    def is_ugly_number(self,num):
        if num<=0:
            return False

        for p in [2,3,5]:
            print('num', num)
            while num % p == 0:
                print('num inside while', num)
                num = num // p
        return num == 1

s = Solution()
val = s.is_ugly_number(14)
print(val)