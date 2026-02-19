# This is similar to leetcode 70. cost of climbing stairs
# find the minimum cost of climbing stairs

# NOTE :
# YOU CAN EITHER FROM THE STEP WITH INDEX 0,
# OR THE STEP WITH INDEX 1

# Time Complexity - O(n)
# Space Complexity - O(n)


# In one solution, we need to cache the recursive solution

# we solve the second solution

# eg: [10,15,20] , 0- Output: 15

# cost is an array here

class Solution:
    def minCostClimbingStairs(self, cost):

        # we are adding 0 for easy calculation
        cost.append(0)

        for i in range(len(cost) - 3, -1, -1):
            # cost[i] = min(cost[i] + cost[i+1], cost[i] + cost[i+2])
            # This can be written as 
            cost[i] += min(cost[i+1], cost[i+2])
        
        return min(cost[0], cost[1])

s = Solution()
val = s.minCostClimbingStairs([10,15,20])
print(val)