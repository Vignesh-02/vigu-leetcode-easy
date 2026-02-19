# You can either climb 1 step or 2 steps
# we have to return the number of ways n can be 3
# answer is 3
# explanation:
# 1. 1 step + 1 step + 1 step
# 2. 1 step + 2 steps
# 3. 2 steps + 1 step
# This is a dynamic programming problem
# We are caching the result also known as memoization
#  we will use recurrence solution


# Time Complexity: O(n)
# Space Complexity; O(n)

# This is like a fibonacci sequence except it starts with 1,1
# we are following a bottom-up dp  approach

class Solution:
    def climbStairs(self, n):
        one, two = 1,1

        for i in range(n-1):
            temp=one
            one=one+two
            two=temp

        return one

s1 = Solution()
print(s1.climbStairs(3))